import 'dart:async';
import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:firebase_auth/firebase_auth.dart';
import 'package:firebase_core/firebase_core.dart';
import 'package:firebase_messaging/firebase_messaging.dart';
import 'package:flutter/foundation.dart';

enum GrammaticalGender { male, female, neutral }

class PushNotificationPayload {
  final String id;
  final String title;
  final String body;
  final Map<String, String>? data;
  final DateTime timestamp;

  const PushNotificationPayload({
    required this.id,
    required this.title,
    required this.body,
    this.data,
    required this.timestamp,
  });
}

class NotificationService {
  final StreamController<PushNotificationPayload> _notificationStreamController =
      StreamController<PushNotificationPayload>.broadcast();

  Stream<PushNotificationPayload> get notificationStream => _notificationStreamController.stream;

  bool _isNotificationsEnabled = true;
  String? _fcmToken;
  StreamSubscription<String>? _tokenRefreshSub;

  bool get isNotificationsEnabled => _isNotificationsEnabled;
  String get fcmToken => _fcmToken ?? 'fcm_token_dev_${DateTime.now().millisecondsSinceEpoch}';

  /// Real permission + token registration (FCM). Web requires a VAPID key
  /// via --dart-define=FCM_VAPID_KEY=...; failures fall back to a dev token
  /// so local/preview builds never crash. Persists the token on the user
  /// doc for server-side push campaigns.
  Future<bool> requestNotificationPermissions() async {
    _isNotificationsEnabled = true;
    try {
      if (Firebase.apps.isEmpty) throw StateError('firebase-not-initialized');
      final messaging = FirebaseMessaging.instance;
      final settings = await messaging.requestPermission(
          alert: true, badge: true, sound: true);
      if (settings.authorizationStatus == AuthorizationStatus.denied) {
        _isNotificationsEnabled = false;
        return false;
      }
      const vapidKey = String.fromEnvironment('FCM_VAPID_KEY');
      final token = await messaging.getToken(
          vapidKey: kIsWeb && vapidKey.isNotEmpty ? vapidKey : null);
      if (token != null && token.isNotEmpty) {
        _fcmToken = token;
        await _persistToken(token);
        _tokenRefreshSub?.cancel();
        _tokenRefreshSub = messaging.onTokenRefresh.listen(_persistToken);
      }
    } catch (_) {
      // Fall through to dev token below (tests, previews, web w/o VAPID).
    }
    _fcmToken ??= 'fcm_token_sparkmatch_${DateTime.now().millisecondsSinceEpoch}';
    return _isNotificationsEnabled;
  }

  Future<void> _persistToken(String token) async {
    try {
      final uid = FirebaseAuth.instance.currentUser?.uid;
      if (uid == null || uid.isEmpty) return;
      await FirebaseFirestore.instance.collection('users').doc(uid).set({
        'fcmToken': token,
        'fcmTokenUpdatedAt': FieldValue.serverTimestamp(),
      }, SetOptions(merge: true));
    } catch (_) {}
  }

  void toggleNotifications(bool enabled) {
    _isNotificationsEnabled = enabled;
  }

  Future<void> _persistToFirestore({
    required String title,
    required String body,
    required String type,
    Map<String, dynamic>? data,
    String? avatarUrl,
  }) async {
    try {
      final uid = FirebaseAuth.instance.currentUser?.uid;
      if (uid != null && uid.isNotEmpty) {
        await FirebaseFirestore.instance
            .collection('users')
            .doc(uid)
            .collection('notifications')
            .add({
          'userId': uid,
          'title': title,
          'body': body,
          'type': type,
          'isRead': false,
          'createdAt': FieldValue.serverTimestamp(),
          'avatarUrl': avatarUrl,
          'data': data,
        });
      }
    } catch (_) {}
  }

  Future<void> sendNotificationToUser({
    required String userId,
    required String title,
    required String body,
    required String type,
    Map<String, dynamic>? data,
    String? avatarUrl,
  }) async {
    if (userId.isEmpty) return;

    try {
      await FirebaseFirestore.instance
          .collection('users')
          .doc(userId)
          .collection('notifications')
          .add({
        'userId': userId,
        'title': title,
        'body': body,
        'type': type,
        'isRead': false,
        'createdAt': FieldValue.serverTimestamp(),
        'avatarUrl': avatarUrl,
        'data': data,
      });

      if (FirebaseAuth.instance.currentUser?.uid == userId) {
        _notificationStreamController.add(
          PushNotificationPayload(
            id: 'notif_${DateTime.now().millisecondsSinceEpoch}',
            title: title,
            body: body,
            data: data?.map((k, v) => MapEntry(k, v.toString())),
            timestamp: DateTime.now(),
          ),
        );
      }
    } catch (_) {}
  }

  GrammaticalGender _detectGender({String? gender, String? name}) {
    if (gender != null && gender.trim().isNotEmpty) {
      final g = gender.toLowerCase().trim();
      if (g.contains('homem') || g.contains('man') || g.contains('masculino') || g.contains('male') || g == 'ele') {
        return GrammaticalGender.male;
      }
      if (g.contains('mulher') || g.contains('woman') || g.contains('feminino') || g.contains('female') || g == 'ela') {
        return GrammaticalGender.female;
      }
    }

    if (name != null && name.trim().isNotEmpty) {
      final firstName = name.trim().split(' ').first.toLowerCase();
      const maleNames = {
        'salésio', 'salesio', 'alves', 'joão', 'joao', 'carlos', 'manuel', 'paulo', 'pedro',
        'tiago', 'lucas', 'gabriel', 'marcos', 'antónio', 'antonio', 'josé', 'jose',
        'mateus', 'daniel', 'miguel', 'rafael', 'bruno', 'rodrigo', 'diogo', 'afonso',
        'guilherme', 'tomás', 'tomas', 'gonçalo', 'goncalo', 'alexandre', 'david',
        'andré', 'andre', 'felipe', 'filipe', 'leandro', 'cláudio', 'claudio', 'hélio', 'helio'
      };
      if (maleNames.contains(firstName)) {
        return GrammaticalGender.male;
      }

      const femaleNames = {
        'amanda', 'érika', 'erika', 'nayla', 'beatriz', 'jéssica', 'jessica', 'neuza', 'aicha',
        'francisca', 'camila', 'kiara', 'yara', 'maria', 'ana', 'carolina', 'inês', 'ines',
        'matilde', 'leonor', 'margarida', 'sofia', 'lara', 'mariana', 'joana', 'catarina',
        'rita', 'sara', 'patrícia', 'patricia', 'marta', 'daniela', 'cláudia', 'claudia', 'tânia', 'tania'
      };
      if (femaleNames.contains(firstName)) {
        return GrammaticalGender.female;
      }

      if (firstName.endsWith('a') || firstName.endsWith('ia') || firstName.endsWith('ina')) {
        return GrammaticalGender.female;
      }
      if (firstName.endsWith('o') || firstName.endsWith('os') || firstName.endsWith('or') || firstName.endsWith('el')) {
        return GrammaticalGender.male;
      }
    }

    return GrammaticalGender.female;
  }

  Future<void> triggerNewMatchNotification({
    required String matchUserName,
    required String matchId,
    String? avatarUrl,
    String? targetUserId,
    String? gender,
  }) async {
    if (!_isNotificationsEnabled) return;

    final detectedGender = _detectGender(gender: gender, name: matchUserName);
    final article = detectedGender == GrammaticalGender.male ? 'o' : 'a';

    final title = '🎉 Deu Match!';
    final body = 'Tu e $article $matchUserName gostaram um do outro! Envia uma mensagem agora.';
    final data = <String, dynamic>{
      'matchId': matchId,
      'type': 'match',
      'userName': matchUserName,
      'gender': detectedGender == GrammaticalGender.male ? 'male' : 'female',
    };
    if (targetUserId != null) {
      data['targetUserId'] = targetUserId;
      data['userId'] = targetUserId;
    }

    final payload = PushNotificationPayload(
      id: 'notif_match_${DateTime.now().millisecondsSinceEpoch}',
      title: title,
      body: body,
      data: data.map((k, v) => MapEntry(k, v.toString())),
      timestamp: DateTime.now(),
    );

    _notificationStreamController.add(payload);
    await _persistToFirestore(
      title: title,
      body: body,
      type: 'match',
      data: data,
      avatarUrl: avatarUrl,
    );
  }

  Future<void> triggerNewMessageNotification({
    required String senderName,
    required String messageSnippet,
    required String matchId,
    String? avatarUrl,
    String? targetUserId,
  }) async {
    if (!_isNotificationsEnabled) return;

    final title = '💬 Nova Mensagem de $senderName';
    final body = messageSnippet;
    final data = <String, dynamic>{
      'matchId': matchId,
      'type': 'chat',
      'userName': senderName,
    };
    if (targetUserId != null) {
      data['targetUserId'] = targetUserId;
      data['userId'] = targetUserId;
    }

    final payload = PushNotificationPayload(
      id: 'notif_msg_${DateTime.now().millisecondsSinceEpoch}',
      title: title,
      body: body,
      data: data.map((k, v) => MapEntry(k, v.toString())),
      timestamp: DateTime.now(),
    );

    _notificationStreamController.add(payload);
    await _persistToFirestore(
      title: title,
      body: body,
      type: 'chat',
      data: data,
      avatarUrl: avatarUrl,
    );
  }

  /// Trigger iHappy style indirect interest notification with Ele/Ela gender awareness
  /// e.g. "Salésio quer que prestes atenção nele... 💖" / "Amanda quer que prestes atenção nela... 💖"
  Future<void> triggerIndirectInterestNotification({
    String? userName,
    String? location,
    String? avatarUrl,
    String? targetUserId,
    String? gender,
  }) async {
    if (!_isNotificationsEnabled) return;

    final name = userName ?? _getRandomName(targetGender: gender);
    final loc = location ?? _getRandomCity();
    final detectedGender = _detectGender(gender: gender, name: name);

    final String chosenBody;
    if (detectedGender == GrammaticalGender.male) {
      final templates = [
        '$name quer que prestes atenção nele... 💖',
        'O $name de $loc esteve a olhar para o teu perfil! 👀✨',
        'Alguém especial em $loc deu-te um like secreto... 🔥',
        'O $name mandou-te um sinal de interesse! Responde agora 💌',
        'Parece que o $name achou o teu perfil irresistível! 😉',
      ];
      chosenBody = (templates..shuffle()).first;
    } else {
      final templates = [
        '$name quer que prestes atenção nela... 💖',
        'A $name de $loc esteve a olhar para o teu perfil! 👀✨',
        'Alguém especial em $loc deu-te um like secreto... 🔥',
        'A $name mandou-te um sinal de interesse! Responde agora 💌',
        'Parece que a $name achou o teu perfil irresistível! 😉',
      ];
      chosenBody = (templates..shuffle()).first;
    }

    final title = '👀 Novo Interesse!';
    final data = <String, dynamic>{
      'type': 'indirect_interest',
      'userName': name,
      'gender': detectedGender == GrammaticalGender.male ? 'male' : 'female',
    };
    if (targetUserId != null) {
      data['targetUserId'] = targetUserId;
      data['userId'] = targetUserId;
    }
    if (location != null) {
      data['location'] = location;
    }

    final payload = PushNotificationPayload(
      id: 'notif_ihappy_${DateTime.now().millisecondsSinceEpoch}',
      title: title,
      body: chosenBody,
      data: data.map((k, v) => MapEntry(k, v.toString())),
      timestamp: DateTime.now(),
    );

    _notificationStreamController.add(payload);
    await _persistToFirestore(
      title: title,
      body: chosenBody,
      type: 'interest',
      data: data,
      avatarUrl: avatarUrl,
    );
  }

  /// Trigger retention reminder notification
  Future<void> triggerRetentionReminderNotification() async {
    if (!_isNotificationsEnabled) return;

    final loc = _getRandomCity();
    final templates = [
      'Há 5 novos perfis autênticos perto de ti em $loc! 🔥',
      'Não fiques de fora! Novas conexões estão à tua espera hoje ✨',
      'Alguém perto de ti em $loc está à procura de conversas sérias 💖',
      'Tens novos visitantes no teu perfil hoje! Entra para conferir 👀',
    ];

    final chosenBody = (templates..shuffle()).first;
    final title = '🔥 SparkMatch Hoje';
    final data = {'type': 'retention'};

    final payload = PushNotificationPayload(
      id: 'notif_retention_${DateTime.now().millisecondsSinceEpoch}',
      title: title,
      body: chosenBody,
      data: data,
      timestamp: DateTime.now(),
    );

    _notificationStreamController.add(payload);
    await _persistToFirestore(
      title: title,
      body: chosenBody,
      type: 'retention',
      data: data,
    );
  }

  /// Trigger photo update suggestion notification
  Future<void> triggerPhotoUpdateSuggestion() async {
    if (!_isNotificationsEnabled) return;

    const title = '📸 Recebe 3x mais Likes!';
    const body = 'Atualiza a tua foto de perfil e destaca-te na tua cidade!';
    final data = {'type': 'photo_suggestion'};

    final payload = PushNotificationPayload(
      id: 'notif_photo_${DateTime.now().millisecondsSinceEpoch}',
      title: title,
      body: body,
      data: data,
      timestamp: DateTime.now(),
    );

    _notificationStreamController.add(payload);
    await _persistToFirestore(
      title: title,
      body: body,
      type: 'photo_suggestion',
      data: data,
    );
  }

  /// Trigger retention hook: Profile visit notification (e.g. "A Adriana acaba de visitar o teu perfil 👀 Devias dizer olá!")
  Future<void> triggerProfileVisitHook({
    String? visitorName,
    String? gender,
    String? location,
    String? avatarUrl,
    String? targetUserId,
  }) async {
    if (!_isNotificationsEnabled) return;

    final name = visitorName ?? _getRandomName(targetGender: gender);
    final detectedGender = _detectGender(gender: gender, name: name);
    final article = detectedGender == GrammaticalGender.male ? 'O' : 'A';

    final title = '👀 Alguém visitou o teu perfil!';
    final body = '$article $name acaba de visitar o teu perfil. Devias dizer olá! 👋✨';
    final data = <String, dynamic>{
      'type': 'profile_visit',
      'userName': name,
      'gender': detectedGender == GrammaticalGender.male ? 'male' : 'female',
    };
    if (targetUserId != null) {
      data['targetUserId'] = targetUserId;
      data['userId'] = targetUserId;
    }

    final payload = PushNotificationPayload(
      id: 'notif_visit_${DateTime.now().millisecondsSinceEpoch}',
      title: title,
      body: body,
      data: data.map((k, v) => MapEntry(k, v.toString())),
      timestamp: DateTime.now(),
    );

    _notificationStreamController.add(payload);
    await _persistToFirestore(
      title: title,
      body: body,
      type: 'profile_visit',
      data: data,
      avatarUrl: avatarUrl,
    );
  }

  /// Trigger retention hook: Profile like notification (e.g. "A Paula gostou do teu perfil 💖 Clica para ver quem é")
  Future<void> triggerProfileLikeHook({
    String? admirerName,
    String? gender,
    String? avatarUrl,
    String? targetUserId,
  }) async {
    if (!_isNotificationsEnabled) return;

    final name = admirerName ?? _getRandomName();
    final detectedGender = _detectGender(gender: gender, name: name);
    final article = detectedGender == GrammaticalGender.male ? 'O' : 'A';

    final title = '💖 Gostaram do teu perfil!';
    final body = '$article $name gostou do teu perfil! Clica para ver antes que desapareça 🔥';
    final data = <String, dynamic>{
      'type': 'profile_like',
      'userName': name,
      'gender': detectedGender == GrammaticalGender.male ? 'male' : 'female',
    };
    if (targetUserId != null) {
      data['targetUserId'] = targetUserId;
      data['userId'] = targetUserId;
    }

    final payload = PushNotificationPayload(
      id: 'notif_like_${DateTime.now().millisecondsSinceEpoch}',
      title: title,
      body: body,
      data: data.map((k, v) => MapEntry(k, v.toString())),
      timestamp: DateTime.now(),
    );

    _notificationStreamController.add(payload);
    await _persistToFirestore(
      title: title,
      body: body,
      type: 'profile_like',
      data: data,
      avatarUrl: avatarUrl,
    );
  }

  /// Trigger retention hook: High affinity match nearby (e.g. "Alguém com 98% de afinidade está perto de ti em Maputo!")
  Future<void> triggerHighAffinityHook({
    String? location,
    int? affinityPercent,
    String? avatarUrl,
    String? targetUserId,
  }) async {
    if (!_isNotificationsEnabled) return;

    final loc = location ?? _getRandomCity();
    final affinity = affinityPercent ?? 98;

    final title = '🔥 Afinidade Alta Detectada!';
    final body = 'Alguém com $affinity% de afinidade está perto de ti em $loc! Entra agora para dar Match!';
    final data = <String, dynamic>{
      'type': 'high_affinity',
      'location': loc,
      'affinity': affinity.toString(),
    };
    if (targetUserId != null) {
      data['targetUserId'] = targetUserId;
      data['userId'] = targetUserId;
    }

    final payload = PushNotificationPayload(
      id: 'notif_affinity_${DateTime.now().millisecondsSinceEpoch}',
      title: title,
      body: body,
      data: data.map((k, v) => MapEntry(k, v.toString())),
      timestamp: DateTime.now(),
    );

    _notificationStreamController.add(payload);
    await _persistToFirestore(
      title: title,
      body: body,
      type: 'high_affinity',
      data: data,
      avatarUrl: avatarUrl,
    );
  }

  /// Trigger retention hook: New profiles in city
  Future<void> triggerNewCityProfilesHook({
    String? location,
    int? count,
    String? avatarUrl,
    String? targetUserId,
  }) async {
    if (!_isNotificationsEnabled) return;

    final loc = location ?? _getRandomCity();
    final total = count ?? 5;

    final title = '📍 Novos Perfis em $loc';
    final body = 'Novos $total perfis adicionados em $loc! Não fiques de fora da conversa hoje ✨';
    final data = <String, dynamic>{
      'type': 'new_profiles',
      'location': loc,
      'count': total.toString(),
    };
    if (targetUserId != null) {
      data['targetUserId'] = targetUserId;
      data['userId'] = targetUserId;
    }

    final payload = PushNotificationPayload(
      id: 'notif_city_${DateTime.now().millisecondsSinceEpoch}',
      title: title,
      body: body,
      data: data.map((k, v) => MapEntry(k, v.toString())),
      timestamp: DateTime.now(),
    );

    _notificationStreamController.add(payload);
    await _persistToFirestore(
      title: title,
      body: body,
      type: 'new_profiles',
      data: data,
      avatarUrl: avatarUrl,
    );
  }

  /// 1. 🎵 Afinidade Cultural & Interesses Reais (CPLP)
  Future<void> triggerCulturalAffinityNotification({
    String? userName,
    String? sharedInterest,
    String? intention,
    String? location,
    String? gender,
    String? avatarUrl,
    String? targetUserId,
  }) async {
    if (!_isNotificationsEnabled) return;

    final name = userName ?? _getRandomName(targetGender: gender);
    final loc = location ?? _getRandomCity();
    final detectedGender = _detectGender(gender: gender, name: name);
    final article = detectedGender == GrammaticalGender.male ? 'o' : 'a';

    final interests = [
      sharedInterest ?? 'Kizomba & Marrabenta',
      'Matapa & praia',
      'Relacionamento Sério',
      'Viagens pela CPLP',
      'Música acústica & Afrobeats',
    ];
    final selectedInterest = sharedInterest ?? (interests..shuffle()).first;

    final templates = [
      '🎵 Tu e $article $name partilham a mesma vibe por $selectedInterest! 94% de afinidade detectada.',
      '💍 Encontrámos alguém em $loc que também procura ${intention ?? "um Relacionamento Sério"}... Vem ver quem é!',
      '🍲 $article $name ama $selectedInterest e acabou de ver o teu perfil... Que tal mandar um olá? 👋',
      '✨ Conexão Cultural autêntica: Tu e $article $name têm gostos musicais e planos de vida idênticos!',
    ];

    final chosenBody = (templates..shuffle()).first;
    final title = '🎵 Sintonia Detectada!';
    final data = <String, dynamic>{
      'type': 'cultural_affinity',
      'userName': name,
      'location': loc,
      'interest': selectedInterest,
      'gender': detectedGender == GrammaticalGender.male ? 'male' : 'female',
    };
    if (targetUserId != null) {
      data['targetUserId'] = targetUserId;
      data['userId'] = targetUserId;
    }

    final payload = PushNotificationPayload(
      id: 'notif_affinity_${DateTime.now().millisecondsSinceEpoch}',
      title: title,
      body: chosenBody,
      data: data.map((k, v) => MapEntry(k, v.toString())),
      timestamp: DateTime.now(),
    );

    _notificationStreamController.add(payload);
    await _persistToFirestore(
      title: title,
      body: chosenBody,
      type: 'cultural_affinity',
      data: data,
      avatarUrl: avatarUrl,
    );
  }

  /// 2. 👀 Curiosidade & Mistério
  Future<void> triggerCuriosityMysteryNotification({
    String? userName,
    String? gender,
    String? location,
    String? avatarUrl,
    String? targetUserId,
  }) async {
    if (!_isNotificationsEnabled) return;

    final name = userName ?? _getRandomName(targetGender: gender);
    final loc = location ?? _getRandomCity();
    final detectedGender = _detectGender(gender: gender, name: name);
    final article = detectedGender == GrammaticalGender.male ? 'O' : 'A';

    final templates = [
      '👀 Alguém passou mais de 30 segundos a olhar para as tuas fotos... Entra para descobrir quem foi!',
      '✨ Recebeste um Like VIP! Alguém em $loc colocou o teu perfil no topo do deck.',
      '⚡ 98% de Química! O algoritmo do SparkMatch encontrou a tua maior compatibilidade desta semana.',
      '🔥 $article $name de $loc mandou-te um sinal de charme discreto... Abre antes que expire!',
    ];

    final chosenBody = (templates..shuffle()).first;
    final title = '👀 Alguém está a olhar para ti...';
    final data = <String, dynamic>{
      'type': 'curiosity_mystery',
      'userName': name,
      'location': loc,
      'gender': detectedGender == GrammaticalGender.male ? 'male' : 'female',
    };
    if (targetUserId != null) {
      data['targetUserId'] = targetUserId;
      data['userId'] = targetUserId;
    }

    final payload = PushNotificationPayload(
      id: 'notif_curiosity_${DateTime.now().millisecondsSinceEpoch}',
      title: title,
      body: chosenBody,
      data: data.map((k, v) => MapEntry(k, v.toString())),
      timestamp: DateTime.now(),
    );

    _notificationStreamController.add(payload);
    await _persistToFirestore(
      title: title,
      body: chosenBody,
      type: 'curiosity_mystery',
      data: data,
      avatarUrl: avatarUrl,
    );
  }

  /// 3. 💬 Anti-Vácuo & Quebra-Gelos Automáticos
  Future<void> triggerAntiVacuoChatNotification({
    required String senderName,
    String? topic,
    String? gender,
    String? matchId,
    String? avatarUrl,
    String? targetUserId,
  }) async {
    if (!_isNotificationsEnabled) return;

    final detectedGender = _detectGender(gender: gender, name: senderName);
    final article = detectedGender == GrammaticalGender.male ? 'O' : 'A';

    final suggestions = [
      '🧊 A conversa com $article $senderName precisa de faísca! Que tal perguntar sobre a última viagem?',
      '⏳ Não deixes o clima arrefecer! $article $senderName respondeu-te e está online agora mesmo.',
      '👑 Deu Match! Tens 24h para enviar a primeira mensagem antes que a conexão desapareça.',
      '💌 $article $senderName fez uma pergunta no chat... Dá resposta e não deixes no vácuo!',
    ];

    final chosenBody = (suggestions..shuffle()).first;
    final title = '💬 Não deixes a conversa morrer!';
    final data = <String, dynamic>{
      'type': 'anti_vacuo',
      'userName': senderName,
      'gender': detectedGender == GrammaticalGender.male ? 'male' : 'female',
    };
    if (matchId != null) {
      data['matchId'] = matchId;
    }
    if (targetUserId != null) {
      data['targetUserId'] = targetUserId;
      data['userId'] = targetUserId;
    }

    final payload = PushNotificationPayload(
      id: 'notif_antivacuo_${DateTime.now().millisecondsSinceEpoch}',
      title: title,
      body: chosenBody,
      data: data.map((k, v) => MapEntry(k, v.toString())),
      timestamp: DateTime.now(),
    );

    _notificationStreamController.add(payload);
    await _persistToFirestore(
      title: title,
      body: chosenBody,
      type: 'anti_vacuo',
      data: data,
      avatarUrl: avatarUrl,
    );
  }

  /// 4. 📍 Picos de Atividade Local & Fim de Semana (FOMO)
  Future<void> triggerCityPeakWeekendNotification({
    String? location,
    String? timeOfDay,
    String? targetUserId,
  }) async {
    if (!_isNotificationsEnabled) return;

    final loc = location ?? _getRandomCity();
    final templates = [
      '🔥 $loc está a ferver hoje! Mais de 120 pessoas ativas no SparkMatch perto de ti agora.',
      '🌴 Fim de tarde perfeito: Quem vai ser a tua companhia para um café na Marginal / Costa do Sol?',
      '✈️ Passaporte CPLP: Há perfis de Lisboa e Luanda à procura de conexões em $loc!',
      '🍹 Sexta-feira à noite no SparkMatch: A tua próxima conversa especial pode começar agora.',
    ];

    final chosenBody = (templates..shuffle()).first;
    final title = '📍 Radar de Conexões em $loc';
    final data = <String, dynamic>{
      'type': 'city_peak',
      'location': loc,
    };
    if (targetUserId != null) {
      data['targetUserId'] = targetUserId;
      data['userId'] = targetUserId;
    }

    final payload = PushNotificationPayload(
      id: 'notif_peak_${DateTime.now().millisecondsSinceEpoch}',
      title: title,
      body: chosenBody,
      data: data.map((k, v) => MapEntry(k, v.toString())),
      timestamp: DateTime.now(),
    );

    _notificationStreamController.add(payload);
    await _persistToFirestore(
      title: title,
      body: chosenBody,
      type: 'city_peak',
      data: data,
    );
  }

  /// 5. 🎁 Gamificação & Recompensas Diárias
  Future<void> triggerDailyRewardGamificationNotification({
    String? reason,
    String? targetUserId,
  }) async {
    if (!_isNotificationsEnabled) return;

    final templates = [
      '🔋 Os teus 5 Swipes diários foram renovados! Vem ver quem apareceu de novo hoje.',
      '⭐ O teu perfil está a fazer sucesso! Estás no top de visualizações da tua cidade esta semana.',
      '📸 Dica de Charme: Adicionar mais uma foto aumenta os teus matches em 3x. Experimenta hoje!',
      '🎁 Presente do dia: O teu perfil foi destacado no radar de 10 novas pessoas!',
    ];

    final chosenBody = reason ?? (templates..shuffle()).first;
    final title = '✨ Bónus Diário SparkMatch';
    final data = <String, dynamic>{
      'type': 'daily_reward',
    };
    if (targetUserId != null) {
      data['targetUserId'] = targetUserId;
      data['userId'] = targetUserId;
    }

    final payload = PushNotificationPayload(
      id: 'notif_reward_${DateTime.now().millisecondsSinceEpoch}',
      title: title,
      body: chosenBody,
      data: data.map((k, v) => MapEntry(k, v.toString())),
      timestamp: DateTime.now(),
    );

    _notificationStreamController.add(payload);
    await _persistToFirestore(
      title: title,
      body: chosenBody,
      type: 'daily_reward',
      data: data,
    );
  }

  String _getRandomName({String? targetGender}) {
    final femaleNames = ['Adriana', 'Paula', 'Kiara', 'Amanda', 'Yara', 'Nayla', 'Beatriz', 'Jéssica', 'Neuza', 'Aicha', 'Francisca', 'Camila'];
    final maleNames = ['Salésio', 'Carlos', 'Tiago', 'Lucas', 'Gabriel', 'Mateus', 'Felipe', 'David', 'Bruno', 'Rodrigo', 'Manuel', 'Alexandre'];

    if (targetGender != null) {
      final g = targetGender.toLowerCase();
      if (g.contains('homem') || g.contains('male') || g.contains('man')) {
        final list = List<String>.from(maleNames)..shuffle();
        return list.first;
      }
      if (g.contains('mulher') || g.contains('female') || g.contains('woman')) {
        final list = List<String>.from(femaleNames)..shuffle();
        return list.first;
      }
    }
    final allNames = [...femaleNames, ...maleNames]..shuffle();
    return allNames.first;
  }

  String _getRandomCity() {
    final cities = ['Luanda', 'Maputo', 'Lisboa', 'Rio de Janeiro', 'Praia', 'Benguela', 'Matola', 'Porto', 'Salvador'];
    cities.shuffle();
    return cities.first;
  }
}
