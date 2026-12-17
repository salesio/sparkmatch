# -*- coding: utf-8 -*-
import os, sys

translations_code = '''import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

class AppLocaleNotifier extends StateNotifier<Locale> {
  AppLocaleNotifier() : super(const Locale('en'));

  void setLanguageCode(String languageCode) {
    state = Locale(languageCode);
  }
}

final appLocaleProvider = StateNotifierProvider<AppLocaleNotifier, Locale>((ref) {
  return AppLocaleNotifier();
});

class LanguageOption {
  final String code;
  final String name;
  final String flag;

  const LanguageOption({required this.code, required this.name, required this.flag});

  String get displayName => '$name $flag';
}

class AppTranslations {
  final String languageCode;

  AppTranslations(this.languageCode);

  static const List<LanguageOption> supportedLanguages = [
    LanguageOption(code: 'en', name: 'English (US)', flag: '🇺🇸'),
    LanguageOption(code: 'pt', name: 'Português', flag: '🇵🇹'),
    LanguageOption(code: 'fr', name: 'Français', flag: '🇫🇷'),
    LanguageOption(code: 'es', name: 'Español', flag: '🇪🇸'),
    LanguageOption(code: 'zu', name: 'isiZulu', flag: '🇿🇦'),
    LanguageOption(code: 'xh', name: 'isiXhosa', flag: '🇿🇦'),
    LanguageOption(code: 'af', name: 'Afrikaans', flag: '🇿🇦'),
    LanguageOption(code: 'sn', name: 'chiShona', flag: '🇿🇼'),
    LanguageOption(code: 'sw', name: 'Kiswahili', flag: '🇹🇿'),
    LanguageOption(code: 'zh', name: '中文 (Chinese)', flag: '🇨🇳'),
  ];

  static final Map<String, Map<String, String>> _localizedValues = {
    'en': {
      'app_name': 'SparkMatch',


      'tagline': 'Where genuine sparks create real connections 🌍✨',


      'get_started': 'Get Started 🚀',


      'already_have_account': 'Already have an account • Sign In 🔑',


      'sign_in': 'Sign In',


      'sign_up': 'Sign Up',


      'create_account': 'Create Your Account',


      'welcome_back': 'Welcome Back',


      'email_address': 'Email Address',


      'password': 'Password',


      'phone_number': 'Phone Number',


      'enter_phone': 'Please enter a valid phone number.',


      'send_code': 'Send SMS Code',


      'verify_code': 'Verify Code',


      'no_account_yet': "Don't have an account yet?",
      'choose_country': 'Select Your Country / Region 📍',


      'choose_country_sub': 'Choose where you are currently based to find matches nearby or worldwide.',


      'search_country': 'Search country...',


      'select_city': 'Select City / Area 🏙️',


      'choose_language': 'Choose Interface Language 🌐',


      'choose_language_sub': 'Select the language you want to use inside SparkMatch.',


      'gender_title': 'Tell Us About Yourself 👤',


      'i_am_a': 'I am a...',


      'looking_for': 'Looking for...',


      'man': 'Man 👨',


      'woman': 'Woman 👩',


      'non_binary': 'Non-Binary / Other 🌈',


      'looking_men': 'Men 👨',


      'looking_women': 'Women 👩',


      'looking_everyone': 'Everyone 👥',


      'continue_btn': 'Continue ➡️',


      'back_btn': 'Back',


      'cancel': 'Cancel',


      'confirm': 'Confirm',


      'account_setup': 'Account & Security 🔐',


      'profile_details': 'Profile Details ✨',


      'first_name': 'First Name',


      'age_label': 'Age (18+)',


      'years_old': 'years',


      'age_required_error': 'You must be at least 18 years old to join SparkMatch.',


      'filters_title': 'Discovery Filters 🔍',


      'global_mode': 'Worldwide Mode (Global Matches) 🌍',


      'global_mode_sub': 'Discover singles from all countries',


      'age_range': 'Age Range',


      'distance': 'Maximum Distance',


      'relationship_goals': 'Relationship Goals',


      'interests_hobbies': 'Interests & Passions',


      'verified_only': 'Verified Profiles Only ✨',


      'verified_only_sub': 'Only show members with badge verification',


      'online_now': 'Online Now 🟢',


      'online_now_sub': 'Show members active right now',


      'apply_filters': 'Apply Filters 🚀',


      'reset_filters': 'Reset All',


      'settings_title': 'Settings & Preferences ⚙️',


      'pro_active': 'SparkMatch Pro Active 👑',


      'pro_free': 'Free SparkMatch Account',


      'pro_perks_subtitle': 'Unlimited Swipes & Global Passport',


      'free_swipes_left': '5 free daily swipes remaining',


      'manage': 'Manage',


      'upgrade_pro': 'Upgrade Pro',


      'language_region': 'Language & Region 🌍',


      'looking_for_title': 'Looking For (Who I want to meet) 👥',


      'women': 'Women 👩',


      'men': 'Men 👨',


      'everyone': 'Everyone 👥',


      'search_radius': 'Search Radius',


      'age_range_preferred': 'Preferred Age Range',


      'push_notifications': 'Push Notifications',


      'notification_center': 'Notification Center',


      'notification_center_sub': 'View history of interests, matches and messages',


      'new_matches': 'New Matches',


      'new_matches_sub': 'Notify when someone likes or matches with you',


      'new_messages': 'New Messages',


      'new_messages_sub': 'Notify when you receive a new chat message',


      'account_management': 'Account Management',


      'pause_account': 'Pause Account',


      'pause_account_sub': 'Temporarily hide your profile from the deck',


      'logout': 'Log Out (Sign Out)',


      'delete_account': 'Delete Account Permanently',


      'delete_account_confirm': 'Are you sure you want to permanently delete your account?',


      'admin_panel': 'Account Management Dashboard (Admin) 👑',


      'admin_manual_pro': 'Manually Activate Pro (Admin)',


      'chat': 'Chat',


      'messages': 'Messages',


      'notifications': 'Notifications',


      'profile': 'Profile',


      'discovery': 'Discovery',


      'likes_you': 'Likes You',


      'choose_on_map': 'Choose on Map 🗺️',


      'refresh_discovery': 'Refresh Discovery 🔄',


      'no_profiles_found': 'No profiles found matching your filters 🌍',


      'try_global_mode': 'Try switching to Global Mode or adjusting your filters.\\nShare SparkMatch with your friends to ignite new connections! 🚀✨',


      'view_profile': 'View Profile',


      'cat_recommended': '🌟 Recommended',


      'cat_goals': '🎯 Same Goals',


      'cat_interests': '✨ Similar Interests',


      'cat_community': '🌍 Same Community',


      'start_chat': 'Chat',


      'searching_profiles': 'Looking for profiles for you...',


      'super_admin_banner': 'Super Admin Account Active 👑 • Lifetime Pro Access to SparkMatch',


      'pro_active_banner': 'SparkMatch Pro Active ⭐ • Unlimited Swipes & Global Passport',


      'trial_mode_banner': 'Free Trial Mode ({days}d) ⏳ • Explore SparkMatch with Full Access',


      'free_mode_banner': 'Free Account • Upgrade to SparkMatch Pro for Unlimited Swipes',


      'keys_legend': 'Keys: ⬅️ Pass  •  ⬆️ Super  •  ➡️ Like  •  Space Undo',


      'back_to_discovery': 'Back to Discovery',


      'matches_and_chats': 'Matches & Chats',


      'no_matches_yet': 'No new matches yet',


      'explore_profiles': 'Explore Profiles',


      'explore_profiles_sub': 'Keep exploring profiles to find genuine connections anywhere in the world! 🌍✨',


      'active_chats': 'Active Chats',


      'no_chats_yet': 'No conversations yet',


      'no_chats_sub': 'When you match with someone, your messages will appear here!',


      'my_profile': 'My Profile',


      'edit_profile': 'Edit Profile',


      'save_profile': 'Save Profile',


      'save_changes': 'Save Profile Changes',


      'my_bio': 'My Bio',


      'about_me': 'About Me',


      'not_for_me': 'Not for me',


      'dealbreakers': 'Dealbreakers 🚫',


      'profile_photos': 'Profile Photos',


      'upload_photo': 'Upload Photo',


      'photo_main': '⭐ Main',


      'photo_added_success': 'New photo added and saved successfully! 🎉',


      'profile_saved_success': 'Profile updated and saved successfully! 💾✨',


      'name_empty_error': 'Name cannot be empty.',


      'type_message': 'Type a message...',


      'offline': 'Offline',


      'online': 'Online',


      'chat_started': 'Conversation started',


      'verified_member': 'Verified Member ✨',


      'super_admin': 'Super Admin 👑',


      'its_a_match': "It's a Match! 🎉",
      'send_spark_msg': 'Send a Spark Message 💬',


      'keep_swiping': 'Keep Swiping',


      'gesture_guide': 'Gesture Guide',


      'step': 'Step',


      'swipe_right_title': 'Swipe Right',


      'swipe_right_desc': 'Interested? Swipe right to like. If they like you back, it is a Match! ❤️',


      'tutorial_badge_like': 'LIKE ➡️',


      'swipe_left_title': 'Swipe Left',


      'swipe_left_desc': 'Not your vibe? Swipe left to pass to the next profile effortlessly. ✖️',


      'tutorial_badge_pass': '⬅️ PASS',


      'swipe_up_title': 'Swipe Up',


      'swipe_up_desc': 'Want to know more? Swipe up or tap View Profile to see all photos, bio, and lifestyle details! 📜',


      'tutorial_badge_view_profile': '⬆️ VIEW FULL PROFILE',


      'chat_connect_title': 'Chat & Connect 💬',


      'chat_connect_desc': 'Do not want to wait for a match? Tap Chat to start a direct message immediately!',


      'tutorial_badge_direct_chat': 'DIRECT CHAT 💬',


      'skip_btn': 'Skip',


      'next_btn': 'Next ➡️',


      'got_it_btn': 'Got It! Let\'s Match 🚀',


      'total_users': 'Total Users',


      'verified_accounts': 'Verified Accounts',


      'pro_subscribers': 'Pro Subscribers 👑',


      'search_users_placeholder': 'Search by name, email, city or country...',


      'admin_restricted_title': 'Restricted Super Admin Access 🛡️',


      'admin_restricted_desc': 'This area is exclusive to system administrators. Please sign in with an authorized Super Admin account.',


      'go_to_login': 'Go to Super Admin Login',


      'welcome_admin': 'Welcome',


      'platform_admin_desc': 'SparkMatch Platform Super Admin',


      'start_support_chat': 'Start Support / Account Chat 💬',


      'downgrade_free': 'Downgrade to Free Tier 🔻',


      'grant_badge': 'Grant Verified Badge ⭐',


      'remove_badge': 'Remove Badge ⭐',


      'delete_user_confirm': 'Are you sure you want to delete this user from Firestore?',


      'delete_permanent': 'Permanently Delete 🗑️',


      'confirm_action': 'Confirm Action',


      'deleting_account_progress': 'Permanently deleting account and data...',


      'account_deleted_success': 'Your account and data have been successfully deleted.',


      'photos_title': 'Photos',


      'logout_title': 'Sign Out',


      'notif_body_cultural': 'Discover members sharing your cultural vibe and passions.',


      'notif_title_tip': '✨ Spark Tip of the Day!',


      'notif_body_tip': 'Add new high-quality photos to triple your match rate!',


        },
    'pt': {
      'app_name': 'SparkMatch',


      'tagline': 'Onde faíscas genuínas criam conexões autênticas 🌍✨',


      'get_started': 'Começar Agora 🚀',


      'already_have_account': 'Já Tenho Conta • Entrar 🔑',


      'sign_in': 'Entrar',


      'sign_up': 'Registar',


      'create_account': 'Criar a Tua Conta',


      'welcome_back': 'Bem-vindo de volta',


      'email_address': 'Endereço de E-mail',


      'password': 'Palavra-passe',


      'phone_number': 'Número de Telemóvel',


      'enter_phone': 'Por favor insere um número de telefone válido.',


      'send_code': 'Enviar Código SMS',


      'verify_code': 'Verificar Código',


      'no_account_yet': 'Ainda não tens conta?',


      'choose_country': 'Seleciona o teu País / Região 📍',


      'choose_country_sub': 'Escolhe onde te encontras para descobrir pessoas por perto ou no mundo.',


      'search_country': 'Pesquisar país...',


      'select_city': 'Seleciona a Cidade / Área 🏙️',


      'choose_language': 'Escolhe o Idioma da Aplicação 🌐',


      'choose_language_sub': 'Seleciona a língua que preferes para ler e comunicar.',


      'gender_title': 'Fala-nos Sobre Ti 👤',


      'i_am_a': 'Eu sou...',


      'looking_for': 'Estou à procura de...',


      'man': 'Homem 👨',


      'woman': 'Mulher 👩',


      'non_binary': 'Não-binário / Outro 🌈',


      'looking_men': 'Homens 👨',


      'looking_women': 'Mulheres 👩',


      'looking_everyone': 'Ambos 👥',


      'continue_btn': 'Continuar ➡️',


      'back_btn': 'Voltar',


      'cancel': 'Cancelar',


      'confirm': 'Confirmar',


      'account_setup': 'Conta & Segurança 🔐',


      'profile_details': 'Detalhes do Perfil ✨',


      'first_name': 'Primeiro Nome',


      'age_label': 'Idade (18+)',


      'years_old': 'anos',


      'age_required_error': 'Deves ter pelo menos 18 anos para entrar na SparkMatch.',


      'filters_title': 'Filtros de Descoberta 🔍',


      'global_mode': 'Modo Global (Ver Mundo Inteiro) 🌍',


      'global_mode_sub': 'Descobre pessoas de todos os países',


      'age_range': 'Faixa Etária',


      'distance': 'Distância Máxima',


      'relationship_goals': 'Objetivos de Relacionamento',


      'interests_hobbies': 'Interesses & Paixões',


      'verified_only': 'Apenas Perfis Verificados ✨',


      'verified_only_sub': 'Mostrar apenas utilizadores com selo de verificação',


      'online_now': 'Online Agora 🟢',


      'online_now_sub': 'Mostrar utilizadores com sessão ativa',


      'apply_filters': 'Aplicar Filtros 🚀',


      'reset_filters': 'Repor Todos',


      'settings_title': 'Definições & Preferências ⚙️',


      'pro_active': 'SparkMatch Pro Ativo 👑',


      'pro_free': 'Conta Gratuita SparkMatch',


      'pro_perks_subtitle': 'Swipes Ilimitados & Modo Passaporte Global',


      'free_swipes_left': '5 swipes diários restantes hoje',


      'manage': 'Gerir',


      'upgrade_pro': 'Upgrade Pro',


      'language_region': 'Idioma & Região 🌍',


      'looking_for_title': 'Procuro (Quem quero conhecer) 👥',


      'women': 'Mulheres 👩',


      'men': 'Homens 👨',


      'everyone': 'Ambos 👥',


      'search_radius': 'Raio de Procura',


      'age_range_preferred': 'Faixa Etária Preferida',


      'push_notifications': 'Notificações Push',


      'notification_center': 'Centro de Notificações',


      'notification_center_sub': 'Ver histórico de interesses, matches e mensagens',


      'new_matches': 'Novos Matches',


      'new_matches_sub': 'Notificar quando alguém te der Match',


      'new_messages': 'Novas Mensagens',


      'new_messages_sub': 'Notificar quando receberes mensagens',


      'account_management': 'Gestão de Conta',


      'pause_account': 'Pausar Conta',


      'pause_account_sub': 'Esconder o teu perfil do deck temporariamente',


      'logout': 'Terminar Sessão (Sair da Conta)',


      'delete_account': 'Eliminar Conta Permanentemente',


      'delete_account_confirm': 'Tens a certeza de que desejas eliminar permanentemente a tua conta?',


      'admin_panel': 'Painel de Gestão de Contas (Admin) 👑',


      'admin_manual_pro': 'Ativar Pro Manualmente (Admin)',


      'chat': 'Conversas',


      'messages': 'Mensagens',


      'notifications': 'Notificações',


      'profile': 'Perfil',


      'discovery': 'Descoberta',


      'likes_you': 'Gostam de Ti',


      'choose_on_map': 'Escolher no Mapa 🗺️',


      'refresh_discovery': 'Atualizar Descoberta 🔄',


      'no_profiles_found': 'Nenhum perfil encontrado com estes filtros 🌍',


      'try_global_mode': 'Experimenta mudar para o Modo Global ou ajustar os teus filtros.\\nPartilha a SparkMatch com amigos para novas conexões! 🚀✨',


      'view_profile': 'Ver Perfil',


      'cat_recommended': '🌟 Recomendados',


      'cat_goals': '🎯 Mesmos Objetivos',


      'cat_interests': '✨ Interesses Semelhantes',


      'cat_community': '🌍 Mesma Comunidade',


      'start_chat': 'Conversar',


      'searching_profiles': 'A procurar perfis para ti...',


      'super_admin_banner': 'Conta Super Admin Ativa 👑 • Acesso Pro Vitalício ao SparkMatch',


      'pro_active_banner': 'SparkMatch Pro Ativo ⭐ • Swipes Ilimitados & Passaporte Global',


      'trial_mode_banner': 'Modo Teste Gratuito ({days}d) ⏳ • Explora o SparkMatch com Acesso Total',


      'free_mode_banner': 'Conta Gratuita • Ativa o SparkMatch Pro para Swipes Ilimitados',


      'keys_legend': 'Teclas: ⬅️ Passar  •  ⬆️ Super  •  ➡️ Gostar  •  Espaço Desfazer',


      'back_to_discovery': 'Voltar à Descoberta',


      'matches_and_chats': 'Matches & Conversas',


      'no_matches_yet': 'Ainda não tens novos matches',


      'explore_profiles': 'Explorar Perfis',


      'explore_profiles_sub': 'Continua a explorar perfis para encontrar conexões autênticas em qualquer parte do mundo! 🌍✨',


      'active_chats': 'Conversas Ativas',


      'no_chats_yet': 'Nenhuma conversa ainda',


      'no_chats_sub': 'Quando deres Match com alguém, as tuas mensagens vão aparecer aqui!',


      'my_profile': 'Meu Perfil',


      'edit_profile': 'Editar Perfil',


      'save_profile': 'Guardar Perfil',


      'save_changes': 'Guardar Alterações no Perfil',


      'my_bio': 'A Minha Bio',


      'about_me': 'Sobre Mim',


      'not_for_me': 'Agora Não',


      'dealbreakers': 'Dealbreakers 🚫',


      'profile_photos': 'Fotos de Perfil',


      'upload_photo': 'Carregar Foto',


      'photo_main': '⭐ Principal',


      'photo_added_success': 'Nova foto adicionada e guardada com sucesso! 🎉',


      'profile_saved_success': 'Perfil atualizado e guardado com sucesso! 💾✨',


      'name_empty_error': 'O nome não pode estar vazio.',


      'type_message': 'Escreve uma mensagem...',


      'offline': 'Offline',


      'online': 'Online',


      'chat_started': 'Conversa iniciada',


      'verified_member': 'Membro Verificado ✨',


      'super_admin': 'Super Admin 👑',


      'its_a_match': 'Deu Match! 🎉',


      'send_spark_msg': 'Enviar Mensagem Spark 💬',


      'keep_swiping': 'Continuar a Explorar',


      'gesture_guide': 'Guia de Gestos',


      'step': 'Passo',


      'swipe_right_title': 'Deslizar para a Direita',


      'swipe_right_desc': 'Interessado? Desliza o cartão para a direita para dar um Gostar. Se a pessoa também gostar de ti, é um Match! ❤️',


      'tutorial_badge_like': 'LIKE / GOSTAR ➡️',


      'swipe_left_title': 'Deslizar para a Esquerda',


      'swipe_left_desc': 'Não é o teu tipo? Desliza para a esquerda para passar ao próximo perfil sem qualquer problema. ✖️',


      'tutorial_badge_pass': '⬅️ PASS / PASSAR',


      'swipe_up_title': 'Deslizar para Cima',


      'swipe_up_desc': 'Queres saber mais? Desliza para cima ou clica em Ver Perfil para ver todas as fotos, bio e detalhes! 📜',


      'tutorial_badge_view_profile': '⬆️ VER PERFIL COMPLETO',


      'chat_connect_title': 'Conversar & Conectar 💬',


      'chat_connect_desc': 'Não queres esperar por um match? Toca no botão Conversar para iniciar uma mensagem directa imediatamente!',


      'tutorial_badge_direct_chat': 'CHAT DIRECTO 💬',


      'skip_btn': 'Saltar',


      'next_btn': 'Seguinte ➡️',


      'got_it_btn': 'Entendido! Vamos ao Match 🚀',


      'total_users': 'Total Utilizadores',


      'verified_accounts': 'Contas Verificadas',


      'pro_subscribers': 'Assinantes Pro 👑',


      'search_users_placeholder': 'Pesquisar por nome, email, cidade ou país...',


      'admin_restricted_title': 'Acesso Restrito ao Super Admin 🛡️',


      'admin_restricted_desc': 'Esta área é exclusiva para o administrador do sistema. Por favor, faça login com a conta de Super Admin.',


      'go_to_login': 'Ir para Login Super Admin',


      'welcome_admin': 'Bem-vindo',


      'platform_admin_desc': 'Super Admin da Plataforma SparkMatch',


      'start_support_chat': 'Iniciar Conversa (Suporte / Conta) 💬',


      'downgrade_free': 'Efetuar Downgrade para Plano Gratuito 🔻',


      'grant_badge': 'Conceder Selo ⭐',


      'remove_badge': 'Remover Selo ⭐',


      'delete_user_confirm': 'Tem a certeza que deseja remover permanentemente este utilizador do Firestore?',


      'delete_permanent': 'Eliminar Permanente 🗑️',


      'confirm_action': 'Confirmar Ação',


      'deleting_account_progress': 'A eliminar conta e dados permanentemente...',


      'account_deleted_success': 'A tua conta e registo no Firebase foram eliminados com sucesso.',


      'photos_title': 'Fotos',


      'logout_title': 'Terminar Sessão',


      'notif_body_cultural': 'Descobre membros com a mesma vibração cultural e paixões.',


      'notif_title_tip': '✨ Dica do Dia!',


      'notif_body_tip': 'Adiciona novas fotos de qualidade para triplicar as tuas conexões!',


        },
    'fr': {
      'app_name': 'SparkMatch',


      'tagline': 'Où de véritables étincelles créent des connexions authentiques 🌍✨',


      'get_started': 'Commencer 🚀',


      'already_have_account': 'Déjà un compte • Se Connecter 🔑',


      'sign_in': 'Se Connecter',


      'sign_up': "S'inscrire",
      'create_account': 'Créer votre compte',


      'welcome_back': 'Bon retour',


      'email_address': 'Adresse E-mail',


      'password': 'Mot de passe',


      'phone_number': 'Numéro de téléphone',


      'enter_phone': 'Veuillez saisir un numéro de téléphone valide.',


      'send_code': 'Envoyer code SMS',


      'verify_code': 'Vérifier le code',


      'no_account_yet': "Pas encore de compte ?",
      'choose_country': 'Sélectionnez votre Pays / Région 📍',


      'choose_country_sub': 'Choisissez où vous résidez pour découvrir des célibataires à proximité ou dans le monde entier.',


      'search_country': 'Rechercher un pays...',


      'select_city': 'Sélectionnez Ville / Région 🏙️',


      'choose_language': "Choisir la Langue de l'Application 🌐",
      'choose_language_sub': 'Sélectionnez la langue que vous préférez utiliser dans SparkMatch.',


      'gender_title': 'Parlez-nous de vous 👤',


      'i_am_a': 'Je suis...',


      'looking_for': 'Je recherche...',


      'man': 'Homme 👨',


      'woman': 'Femme 👩',


      'non_binary': 'Non-binaire / Autre 🌈',


      'looking_men': 'Hommes 👨',


      'looking_women': 'Femmes 👩',


      'looking_everyone': 'Tous 👥',


      'continue_btn': 'Continuer ➡️',


      'back_btn': 'Retour',


      'cancel': 'Annuler',


      'confirm': 'Confirmer',


      'account_setup': 'Compte & Sécurité 🔐',


      'profile_details': 'Détails du Profil ✨',


      'first_name': 'Prénom',


      'age_label': 'Âge (18+)',


      'years_old': 'ans',


      'age_required_error': 'Vous devez avoir au moins 18 ans pour rejoindre SparkMatch.',


      'filters_title': 'Filtres de Découverte 🔍',


      'global_mode': 'Mode Mondial (Monde Entier) 🌍',


      'global_mode_sub': 'Découvrez des célibataires de tous les pays',


      'age_range': "Tranche d'âge",
      'distance': 'Distance Maximale',


      'relationship_goals': 'Objectifs de Relation',


      'interests_hobbies': 'Intérêts & Passions',


      'verified_only': 'Profils Vérifiés Uniquement ✨',


      'verified_only_sub': 'Afficher uniquement les membres avec badge vérifié',


      'online_now': 'En Ligne Maintenant 🟢',


      'online_now_sub': 'Afficher les membres actifs actuellement',


      'apply_filters': 'Appliquer les Filtres 🚀',


      'reset_filters': 'Réinitialiser Tout',


      'settings_title': 'Paramètres & Préférences ⚙️',


      'pro_active': 'SparkMatch Pro Actif 👑',


      'pro_free': 'Compte Gratuit SparkMatch',


      'pro_perks_subtitle': 'Swipes Illimités & Mode Passeport Global',


      'free_swipes_left': '5 swipes gratuits restants aujourd’hui',


      'manage': 'Gérer',


      'upgrade_pro': 'Passer à Pro',


      'language_region': 'Langue & Région 🌍',


      'looking_for_title': 'Je Recherche (Qui je souhaite rencontrer) 👥',


      'women': 'Femmes 👩',


      'men': 'Hommes 👨',


      'everyone': 'Tous 👥',


      'search_radius': 'Rayon de Recherche',


      'age_range_preferred': "Tranche d'Âge Préférée",
      'push_notifications': 'Notifications Push',


      'notification_center': 'Centre de Notifications',


      'notification_center_sub': "Voir l'historique des intérêts, matches et messages",
      'new_matches': 'Nouveaux Matches',


      'new_matches_sub': 'Notifier lorsque quelqu’un vous like ou matche avec vous',


      'new_messages': 'Nouveaux Messages',


      'new_messages_sub': 'Notifier lors de la réception de messages',


      'account_management': 'Gestion du Compte',


      'pause_account': 'Mettre le Compte en Pause',


      'pause_account_sub': 'Masquer temporairement votre profil du jeu de cartes',


      'logout': 'Se Déconnecter',


      'delete_account': 'Supprimer Définitivement le Compte',


      'delete_account_confirm': 'Êtes-vous sûr de vouloir supprimer définitivement votre compte ?',


      'admin_panel': 'Tableau de Bord Super Admin 👑',


      'admin_manual_pro': 'Activer Pro Manuellement (Admin)',


      'chat': 'Discussions',


      'messages': 'Messages',


      'notifications': 'Notifications',


      'profile': 'Profil',


      'discovery': 'Découverte',


      'likes_you': 'Vous Aiment',


      'choose_on_map': 'Choisir sur la Carte 🗺️',


      'refresh_discovery': 'Actualiser la Découverte 🔄',


      'no_profiles_found': 'Aucun profil trouvé correspondant à vos filtres 🌍',


      'try_global_mode': 'Essayez de passer en Mode Mondial ou d’ajuster vos filtres.\\nPartagez SparkMatch avec vos amis pour de nouvelles connexions ! 🚀✨',


      'view_profile': 'Voir Profil',


      'cat_recommended': '🌟 Recommandés',


      'cat_goals': '🎯 Mêmes Objectifs',


      'cat_interests': '✨ Intérêts Similaires',


      'cat_community': '🌍 Même Communauté',


      'start_chat': 'Discuter',


      'searching_profiles': 'Recherche de profils en cours...',


      'super_admin_banner': 'Compte Super Admin Actif 👑 • Accès Pro Illimité',


      'pro_active_banner': 'SparkMatch Pro Actif ⭐ • Swipes Illimités & Passeport Global',


      'trial_mode_banner': "Mode Essai Gratuit ({days}j) ⏳ • Accès Total à SparkMatch",
      'free_mode_banner': 'Compte Gratuit • Passez à SparkMatch Pro pour des Swipes Illimités',


      'keys_legend': 'Touches: ⬅️ Passer  •  ⬆️ Super  •  ➡️ Liker  •  Espace Annuler',


      'back_to_discovery': 'Retour à la Découverte',


      'matches_and_chats': 'Matches & Discussions',


      'no_matches_yet': 'Aucun nouveau match pour le moment',


      'explore_profiles': 'Explorer les Profils',


      'explore_profiles_sub': 'Continuez à explorer pour trouver des connexions authentiques partout dans le monde ! 🌍✨',


      'active_chats': 'Discussions Actives',


      'no_chats_yet': 'Aucune conversation pour l’instant',


      'no_chats_sub': 'Lorsque vous matchez avec quelqu’un, vos messages apparaîtront ici !',


      'my_profile': 'Mon Profil',


      'edit_profile': 'Modifier Profil',


      'save_profile': 'Enregistrer Profil',


      'save_changes': 'Enregistrer les Modifications',


      'my_bio': 'Ma Biographie',


      'about_me': 'À Propos de Moi',


      'not_for_me': 'Pas pour moi',


      'dealbreakers': 'Rédhibitoires 🚫',


      'profile_photos': 'Photos de Profil',


      'upload_photo': 'Ajouter Photo',


      'photo_main': '⭐ Principale',


      'photo_added_success': 'Nouvelle photo ajoutée et enregistrée ! 🎉',


      'profile_saved_success': 'Profil mis à jour avec succès ! 💾✨',


      'name_empty_error': 'Le prénom ne peut pas être vide.',


      'type_message': 'Écrivez un message...',


      'offline': 'Hors ligne',


      'online': 'En ligne',


      'chat_started': 'Discussion commencée',


      'verified_member': 'Membre Vérifié ✨',


      'super_admin': 'Super Admin 👑',


      'its_a_match': "C'est un Match ! 🎉",
      'send_spark_msg': 'Envoyer un Message Spark 💬',


      'keep_swiping': 'Continuer à Découvrir',


      'gesture_guide': 'Guide des Gestes',


      'step': 'Étape',


      'swipe_right_title': 'Glisser vers la Droite',


      'swipe_right_desc': 'Intéressé ? Glissez vers la droite pour aimer. Si l\'intérêt est réciproque, c\'est un Match ! ❤️',


      'tutorial_badge_like': 'LIKE ➡️',


      'swipe_left_title': 'Glisser vers la Gauche',


      'swipe_left_desc': 'Pas votre genre ? Glissez vers la gauche pour passer au profil suivant sans souci. ✖️',


      'tutorial_badge_pass': '⬅️ PASSER',


      'swipe_up_title': 'Glisser vers le Haut',


      'swipe_up_desc': 'En savoir plus ? Glissez vers le haut ou appuyez sur Voir Profil pour découvrir photos et bio ! 📜',


      'tutorial_badge_view_profile': '⬆️ VOIR LE PROFIL COMPLET',


      'chat_connect_title': 'Discuter & Connecter 💬',


      'chat_connect_desc': 'Pas envie d\'attendre un match ? Cliquez sur Discuter pour envoyer un message direct immédiatement !',


      'tutorial_badge_direct_chat': 'CHAT DIRECT 💬',


      'skip_btn': 'Passer',


      'next_btn': 'Suivant ➡️',


      'got_it_btn': 'Compris ! Trouvons un Match 🚀',


      'total_users': 'Total Utilisateurs',


      'verified_accounts': 'Comptes Vérifiés',


      'pro_subscribers': 'Abonnés Pro 👑',


      'search_users_placeholder': 'Rechercher par nom, email, ville ou pays...',


      'admin_restricted_title': 'Accès Réservé au Super Admin 🛡️',


      'admin_restricted_desc': 'Cet espace est réservé aux administrateurs du système. Veuillez vous connecter avec un compte Super Admin.',


      'go_to_login': 'Connexion Super Admin',


      'welcome_admin': 'Bienvenue',


      'platform_admin_desc': 'Super Admin de la Plateforme SparkMatch',


      'start_support_chat': 'Démarrer Discussion (Support) 💬',


      'downgrade_free': 'Rétrograder au Plan Gratuit 🔻',


      'grant_badge': 'Accorder le Badge ⭐',


      'remove_badge': 'Retirer le Badge ⭐',


      'delete_user_confirm': 'Êtes-vous sûr de vouloir supprimer cet utilisateur de Firestore ?',


      'delete_permanent': 'Supprimer Définitivement 🗑️',


      'confirm_action': 'Confirmer l\'Action',


      'deleting_account_progress': 'Suppression définitive du compte et des données...',


      'account_deleted_success': 'Votre compte et vos données ont été supprimés avec succès.',


      'photos_title': 'Photos',


      'logout_title': 'Se Déconnecter',


      'notif_body_cultural': 'Découvrez des célibataires partageant vos passions et votre culture.',


      'notif_title_tip': '✨ Astuce du Jour !',


      'notif_body_tip': 'Ajoutez de nouvelles photos pour tripler vos matchs !',


        },
    'es': {
      'app_name': 'SparkMatch',


      'tagline': 'Donde chispas genuinas crean conexiones auténticas 🌍✨',


      'get_started': 'Comenzar Ahora 🚀',


      'already_have_account': 'Ya tengo una cuenta • Iniciar Sesión 🔑',


      'sign_in': 'Iniciar Sesión',


      'sign_up': 'Registrarse',


      'create_account': 'Crea Tu Cuenta',


      'welcome_back': 'Bienvenido de nuevo',


      'email_address': 'Correo Electrónico',


      'password': 'Contraseña',


      'phone_number': 'Número de Teléfono',


      'enter_phone': 'Por favor introduce un número de teléfono válido.',


      'send_code': 'Enviar Código SMS',


      'verify_code': 'Verificar Código',


      'no_account_yet': '¿Aún no tienes cuenta?',


      'choose_country': 'Selecciona Tu País / Región 📍',


      'choose_country_sub': 'Elige dónde te encuentras para descubrir personas cerca o en todo el mundo.',


      'search_country': 'Buscar país...',


      'select_city': 'Selecciona Ciudad / Área 🏙️',


      'choose_language': 'Elige el Idioma de la Aplicación 🌐',


      'choose_language_sub': 'Selecciona el idioma que prefieres usar en SparkMatch.',


      'gender_title': 'Cuéntanos Sobre Ti 👤',


      'i_am_a': 'Soy...',


      'looking_for': 'Busco...',


      'man': 'Hombre 👨',


      'woman': 'Mujher 👩',


      'non_binary': 'No binario / Otro 🌈',


      'looking_men': 'Hombres 👨',


      'looking_women': 'Mujeres 👩',


      'looking_everyone': 'Todos 👥',


      'continue_btn': 'Continuar ➡️',


      'back_btn': 'Atrás',


      'cancel': 'Cancelar',


      'confirm': 'Confirmar',


      'account_setup': 'Cuenta & Seguridad 🔐',


      'profile_details': 'Detalles del Perfil ✨',


      'first_name': 'Nombre',


      'age_label': 'Edad (18+)',


      'years_old': 'años',


      'age_required_error': 'Debes tener al menos 18 años para unirte a SparkMatch.',


      'filters_title': 'Filtros de Descubrimiento 🔍',


      'global_mode': 'Modo Global (Mundo Entero) 🌍',


      'global_mode_sub': 'Descubre solteros de todos los países',


      'age_range': 'Rango de Edad',


      'distance': 'Distancia Máxima',


      'relationship_goals': 'Objetivos de Relación',


      'interests_hobbies': 'Intereses & Pasiones',


      'verified_only': 'Solo Perfiles Verificados ✨',


      'verified_only_sub': 'Mostrar solo usuarios con verificación',


      'online_now': 'En Línea Ahora 🟢',


      'online_now_sub': 'Mostrar miembros activos actualmente',


      'apply_filters': 'Aplicar Filtros 🚀',


      'reset_filters': 'Restablecer Todo',


      'settings_title': 'Ajustes & Preferencias ⚙️',


      'pro_active': 'SparkMatch Pro Activo 👑',


      'pro_free': 'Cuenta Gratuita SparkMatch',


      'pro_perks_subtitle': 'Swipes Ilimitados & Modo Pasaporte Global',


      'free_swipes_left': '5 swipes diarios restantes hoy',


      'manage': 'Administrar',


      'upgrade_pro': 'Mejorar a Pro',


      'language_region': 'Idioma & Región 🌍',


      'looking_for_title': 'Busco (A quién quiero conocer) 👥',


      'women': 'Mujeres 👩',


      'men': 'Hombres 👨',


      'everyone': 'Todos 👥',


      'search_radius': 'Radio de Búsqueda',


      'age_range_preferred': 'Rango de Edad Preferido',


      'push_notifications': 'Notificaciones Push',


      'notification_center': 'Centro de Notificaciones',


      'notification_center_sub': 'Ver historial de intereses, matches y mensajes',


      'new_matches': 'Nuevos Matches',


      'new_matches_sub': 'Notificar cuando alguien te dé Match',


      'new_messages': 'Nuevos Mensajes',


      'new_messages_sub': 'Notificar al recibir mensajes de chat',


      'account_management': 'Gestión de Cuenta',


      'pause_account': 'Pausar Cuenta',


      'pause_account_sub': 'Ocultar temporalmente tu perfil de la baraja',


      'logout': 'Cerrar Sesión',


      'delete_account': 'Eliminar Cuenta Permanentemente',


      'delete_account_confirm': '¿Estás seguro de que deseas eliminar permanentemente tu cuenta?',


      'admin_panel': 'Panel de Control Super Admin 👑',


      'admin_manual_pro': 'Activar Pro Manualmente (Admin)',


      'chat': 'Chat',


      'messages': 'Mensajes',


      'notifications': 'Notificaciones',


      'profile': 'Perfil',


      'discovery': 'Descubrimiento',


      'likes_you': 'Les Gustas',


      'choose_on_map': 'Elegir en el Mapa 🗺️',


      'refresh_discovery': 'Actualizar Descubrimiento 🔄',


      'no_profiles_found': 'No se encontraron perfiles con estos filtros 🌍',


      'try_global_mode': 'Prueba a cambiar al Modo Global o ajustar tus filtros.\\n¡Comparte SparkMatch con amigos para nuevas conexiones! 🚀✨',


      'view_profile': 'Ver Perfil',


      'cat_recommended': '🌟 Recomendados',


      'cat_goals': '🎯 Mismos Objetivos',


      'cat_interests': '✨ Intereses Similares',


      'cat_community': '🌍 Misma Comunidad',


      'start_chat': 'Chatear',


      'searching_profiles': 'Buscando perfiles para ti...',


      'super_admin_banner': 'Cuenta Super Admin Activa 👑 • Acceso Pro Ilimitado',


      'pro_active_banner': 'SparkMatch Pro Activo ⭐ • Swipes Ilimitados & Pasaporte Global',


      'trial_mode_banner': 'Modo Prueba Gratuita ({days}d) ⏳ • Explora SparkMatch con Acceso Total',


      'free_mode_banner': 'Cuenta Gratuita • Activa SparkMatch Pro para Swipes Ilimitados',


      'keys_legend': 'Teclas: ⬅️ Pasar  •  ⬆️ Super  •  ➡️ Me Gusta  •  Espacio Deshacer',


      'back_to_discovery': 'Volver al Descubrimiento',


      'matches_and_chats': 'Matches & Chats',


      'no_matches_yet': 'Aún no tienes nuevos matches',


      'explore_profiles': 'Explorar Perfiles',


      'explore_profiles_sub': '¡Sigue explorando perfiles para encontrar conexiones auténticas en cualquier parte del mundo! 🌍✨',


      'active_chats': 'Chats Activos',


      'no_chats_yet': 'Sin conversaciones todavía',


      'no_chats_sub': '¡Cuando hagas Match con alguien, tus mensajes aparecerán aquí!',


      'my_profile': 'Mi Perfil',


      'edit_profile': 'Editar Perfil',


      'save_profile': 'Guardar Perfil',


      'save_changes': 'Guardar Cambios del Perfil',


      'my_bio': 'Mi Biografía',


      'about_me': 'Sobre Mí',


      'not_for_me': 'Ahora No',


      'dealbreakers': 'Innegociables 🚫',


      'profile_photos': 'Fotos de Perfil',


      'upload_photo': 'Subir Foto',


      'photo_main': '⭐ Principal',


      'photo_added_success': '¡Nueva foto añadida y guardada con éxito! 🎉',


      'profile_saved_success': '¡Perfil actualizado y guardado con éxito! 💾✨',


      'name_empty_error': 'El nombre no puede estar vacío.',


      'type_message': 'Escribe un mensaje...',


      'offline': 'Desconectado',


      'online': 'En línea',


      'chat_started': 'Conversación iniciada',


      'verified_member': 'Miembro Verificado ✨',


      'super_admin': 'Super Admin 👑',


      'its_a_match': '¡Es un Match! 🎉',


      'send_spark_msg': 'Enviar Mensaje Spark 💬',


      'keep_swiping': 'Seguir Explorando',


      'gesture_guide': 'Guía de Gestos',


      'step': 'Paso',


      'swipe_right_title': 'Deslizar a la Derecha',


      'swipe_right_desc': '¿Interesado? Desliza a la derecha para dar Me Gusta. Si también le gustas, ¡es un Match! ❤️',


      'tutorial_badge_like': 'LIKE ➡️',


      'swipe_left_title': 'Deslizar a la Izquierda',


      'swipe_left_desc': '¿No es tu tipo? Desliza a la izquierda para pasar al siguiente perfil fácilmente. ✖️',


      'tutorial_badge_pass': '⬅️ PASAR',


      'swipe_up_title': 'Deslizar hacia Arriba',


      'swipe_up_desc': '¿Quieres saber más? Desliza hacia arriba o toca Ver Perfil para ver fotos, biografía y detalles! 📜',


      'tutorial_badge_view_profile': '⬆️ VER PERFIL COMPLETO',


      'chat_connect_title': 'Chatear y Conectar 💬',


      'chat_connect_desc': '¿No quieres esperar un match? Toca Chatear para enviar un mensaje directo de inmediato.',


      'tutorial_badge_direct_chat': 'CHAT DIRECTO 💬',


      'skip_btn': 'Saltar',


      'next_btn': 'Siguiente ➡️',


      'got_it_btn': '¡Entendido! Vamos al Match 🚀',


      'total_users': 'Total Usuarios',


      'verified_accounts': 'Cuentas Verificadas',


      'pro_subscribers': 'Suscriptores Pro 👑',


      'search_users_placeholder': 'Buscar por nombre, correo, ciudad o país...',


      'admin_restricted_title': 'Acceso Restringido Super Admin 🛡️',


      'admin_restricted_desc': 'Esta área es exclusiva para administradores. Por favor inicia sesión con una cuenta de Super Admin.',


      'go_to_login': 'Ir a Login Super Admin',


      'welcome_admin': 'Bienvenido',


      'platform_admin_desc': 'Super Admin de la Plataforma SparkMatch',


      'start_support_chat': 'Iniciar Chat (Soporte / Cuenta) 💬',


      'downgrade_free': 'Degradar a Plan Gratuito 🔻',


      'grant_badge': 'Otorgar Insignia ⭐',


      'remove_badge': 'Quitar Insignia ⭐',


      'delete_user_confirm': '¿Seguro que deseas eliminar este usuario de Firestore?',


      'delete_permanent': 'Eliminar Permanente 🗑️',


      'confirm_action': 'Confirmar Acción',


      'deleting_account_progress': 'Eliminando cuenta y datos permanentemente...',


      'account_deleted_success': 'Tu cuenta y registro han sido eliminados con éxito.',


      'photos_title': 'Fotos',


      'logout_title': 'Cerrar Sesión',


      'notif_body_cultural': 'Descubre solteros con tu misma vibra cultural y pasiones.',


      'notif_title_tip': '✨ ¡Consejo del Día!',


      'notif_body_tip': '¡Añade fotos de alta calidad para triplicar tus matches!',


        },
    'zu': {
      'app_name': 'SparkMatch',


      'tagline': 'Lapho othando lweqiniso luqala khona 🌍✨',


      'get_started': 'Qala Manje 🚀',


      'already_have_account': 'Sengivele ngine-akhawunti • Ngena 🔑',


      'sign_in': 'Ngena',


      'sign_up': 'Bhalisa',


      'create_account': 'Dala I-akhawunti Yakho',


      'welcome_back': 'Siyakwamukela futhi',


      'email_address': 'Ikheli Le-imeyili',


      'password': 'Iphasiwedi',


      'phone_number': 'Inombolo Yocingo',


      'enter_phone': 'Sicela ufake inombolo yocingo esebenzayo.',


      'send_code': 'Thumela Ikhodi Ye-SMS',


      'verify_code': 'Qinisekisa Ikhodi',


      'no_account_yet': 'Awunayo i-akhawunti okwamanje?',


      'choose_country': 'Khetha Izwe Lakho 📍',


      'choose_country_sub': 'Khetha indawo okuyo ukuze uthole abantu abaseduze nawe noma emhlabeni jikelele.',


      'search_country': 'Sesha izwe...',


      'select_city': 'Khetha Idolobha 🏙️',


      'choose_language': 'Khetha Ulimi Lwe-App 🌐',


      'choose_language_sub': 'Khetha ulimi ofuna ukulusebenzisa ku-SparkMatch.',


      'gender_title': 'Sitshele Ngawe 👤',


      'i_am_a': 'Ngingu...',


      'looking_for': 'Ngifuna...',


      'man': 'Owesilisa 👨',


      'woman': 'Owesifazane 👩',


      'non_binary': 'Omunye 🌈',


      'looking_men': 'Abesilisa 👨',


      'looking_women': 'Abesifazane 👩',


      'looking_everyone': 'Bonke 👥',


      'continue_btn': 'Qhubeka ➡️',


      'back_btn': 'Emuva',


      'cancel': 'Khansela',


      'confirm': 'Qinisekisa',


      'account_setup': 'I-akhawunti Nokuphepha 🔐',


      'profile_details': 'Imininingwane Yephrofayili ✨',


      'first_name': 'Igama Lokuqala',


      'age_label': 'Ubudala (18+)',


      'years_old': 'iminyaka',


      'age_required_error': 'Kumele ube neminyaka okungenani engu-18 ukuze ujoyine i-SparkMatch.',


      'filters_title': 'Izihlungi Zokusesha 🔍',


      'global_mode': 'Imodi Yomhlaba Wonke 🌍',


      'global_mode_sub': 'Thola abantu abavela kuwo wonke amazwe',


      'age_range': 'Ubudala',


      'distance': 'Ibanga Eliphezulu',


      'relationship_goals': 'Izinhloso Zothando',


      'interests_hobbies': 'Izinto Ozithandayo',


      'verified_only': 'Amaphrofayili Aqinisekisiwe Kuphela ✨',


      'verified_only_sub': 'Khombisa kuphela abasebenzisi abaqinisekisiwe',


      'online_now': 'Aku-inthanethi Manje 🟢',


      'online_now_sub': 'Khombisa abasebenzisi abasebenza manje',


      'apply_filters': 'Faka Izihlungi 🚀',


      'reset_filters': 'Setha Kabusha',


      'settings_title': 'Izilungiselelo Nokuncamelayo ⚙️',


      'pro_active': 'I-SparkMatch Pro Iyasebenza 👑',


      'pro_free': 'I-akhawunti Yamahhala',


      'pro_perks_subtitle': 'Ama-swipe Angapheli & Iphasiphothi Yomhlaba',


      'free_swipes_left': 'Kusele ama-swipe angu-5 mahhala namuhla',


      'manage': 'Phatha',


      'upgrade_pro': 'Thuthukela ku-Pro',


      'language_region': 'Ulimi Nendawo 🌍',


      'looking_for_title': 'Engikufunayo (Engifuna ukuhlangana nabo) 👥',


      'women': 'Abesifazane 👩',


      'men': 'Abesilisa 👨',


      'everyone': 'Bonke 👥',


      'search_radius': 'Ibanga Lokusesha',


      'age_range_preferred': 'Ubudala Obuncanyelwayo',


      'push_notifications': 'Izaziso',


      'notification_center': 'Isikhungo Sezaziso',


      'notification_center_sub': 'Buka umlando wezintshisekelo, ukufana nemiyalezo',


      'new_matches': 'Abantu Abasha Ohlangane Nabo',


      'new_matches_sub': 'Thola isaziso uma umuntu ekuthanda noma nihlangana',


      'new_messages': 'Imiyalezo Emisha',


      'new_messages_sub': 'Thola isaziso uma uthola umyalezo',


      'account_management': 'Ukuphathwa Kwe-akhawunti',


      'pause_account': 'Misa I-akhawunti Okwesikhashana',


      'pause_account_sub': 'Fihla iphrofayili yakho okwesikhashana',


      'logout': 'Phuma Ku-akhawunti',


      'delete_account': 'Sula I-akhawunti Unomphela',


      'delete_account_confirm': 'Uqinisekile ukuthi ufuna ukusula i-akhawunti yakho unomphela?',


      'admin_panel': 'Iphaneli Yokulawula (Admin) 👑',


      'admin_manual_pro': 'Yenza i-Pro Isebenze Ngezandla (Admin)',


      'chat': 'Xoxa',


      'messages': 'Imiyalezo',


      'notifications': 'Izaziso',


      'profile': 'Iphrofayili',


      'discovery': 'Thola Abantu',


      'likes_you': 'Abakuthandayo',


      'choose_on_map': 'Khetha Ebalazweni 🗺️',


      'refresh_discovery': 'Vuselela 🔄',


      'no_profiles_found': 'Awekho amaphrofayili atholakele 🌍',


      'try_global_mode': 'Zama ukushintshela Kumodi Yomhlaba Wonke.\\nYabelana nge-SparkMatch nabangane! 🚀✨',


      'view_profile': 'Buka Iphrofayili',


      'cat_recommended': '🌟 Kunconywe Wena',


      'cat_goals': '🎯 Izinhloso Ezifanayo',


      'cat_interests': '✨ Izintshisekelo Ezifanayo',


      'cat_community': '🌍 Umphakathi Ofanayo',


      'start_chat': 'Xoxa',


      'searching_profiles': 'Kuseshwa amaphrofayili akho...',


      'super_admin_banner': 'I-akhawunti ye-Super Admin Iyasebenza 👑 • Ukufinyelela Kwe-Pro Kwaphakade',


      'pro_active_banner': 'I-SparkMatch Pro Iyasebenza ⭐ • Ama-swipe Angapheli & Iphasiphothi Yomhlaba',


      'trial_mode_banner': 'Imodi Yokuhlola Yamahhala ({days}d) ⏳ • Hlola i-SparkMatch Ngokugcwele',


      'free_mode_banner': 'I-akhawunti Yamahhala • Thuthukela ku-Pro ukuze uthole ama-swipe angapheli',


      'keys_legend': 'Izinkinobho: ⬅️ Dlula  •  ⬆️ Super  •  ➡️ Thanda  •  Space Hlehlisa',


      'back_to_discovery': 'Buyela Ekutholeni Abantu',


      'matches_and_chats': 'Abahlangene & Izingxoxo',


      'no_matches_yet': 'Awekho amameshi amasha okwamanje',


      'explore_profiles': 'Hlola Amaphrofayili',


      'explore_profiles_sub': 'Qhubeka uhlola amaphrofayili ukuze uthole abantu bangempela noma kuphi emhlabeni! 🌍✨',


      'active_chats': 'Izingxoxo Ezisebenzayo',


      'no_chats_yet': 'Azikho izingxoxo okwamanje',


      'no_chats_sub': 'Uma nihlangana nomuntu, imiyalezo yakho izovela lapha!',


      'my_profile': 'Iphrofayili Yami',


      'edit_profile': 'Hlela Iphrofayili',


      'save_profile': 'Gcina Iphrofayili',


      'save_changes': 'Gcina Izinguquko Zephrofayili',


      'my_bio': 'I-Bio Yami',


      'about_me': 'Mayelana Nami',


      'not_for_me': 'Hhayi Mina',


      'dealbreakers': 'Okungavumelekile 🚫',


      'profile_photos': 'Izithombe Zephrofayili',


      'upload_photo': 'Faka Isithombe',


      'photo_main': '⭐ Isithombe Esikhulu',


      'photo_added_success': 'Isithombe esisha sengeziwe futhi sagcinwa! 🎉',


      'profile_saved_success': 'Iphrofayili ibuyekeziwe futhi yagcinwa ngempumelelo! 💾✨',


      'name_empty_error': 'Igama alikwazi ukuba yize.',


      'type_message': 'Bhala umyalezo...',


      'offline': 'Akukho ku-inthanethi',


      'online': 'Aku-inthanethi',


      'chat_started': 'Ingxoxo iqalile',


      'verified_member': 'Ilungu Eliqinisekisiwe ✨',


      'super_admin': 'I-Super Admin 👑',


      'its_a_match': 'Nihlangene! 🎉',


      'send_spark_msg': 'Thumela Umyalezo we-Spark 💬',


      'keep_swiping': 'Qhubeka Nokuhlola',


      'gesture_guide': 'Umhlahlandlela Wokushayela',


      'step': 'Isinyathelo',


      'swipe_right_title': 'Shayela Kwesokudla',


      'swipe_right_desc': 'Uyakuthanda? Shayela kwesokudla ukuthanda. Uma naye ekuthanda, yi-Match! ❤️',


      'tutorial_badge_like': 'THANDA ➡️',


      'swipe_left_title': 'Shayela Kwesobunxele',


      'swipe_left_desc': 'Akulona uhlobo lwakho? Shayela kwesobunxele ukuya kweyalandelayo. ✖️',


      'tutorial_badge_pass': '⬅️ DEDELA',


      'swipe_up_title': 'Shayela Phezulu',


      'swipe_up_desc': 'Ufuna ukwazi kabanzi? Shayela phezulu ukuze ubone zonke izithombe ne-bio! 📜',


      'tutorial_badge_view_profile': '⬆️ BUKA IPHROFAYILI EGCWELE',


      'chat_connect_title': 'Xoxa & Xhuma 💬',


      'chat_connect_desc': 'Awufuni ukulinda i-match? Thinta Xoxa ukuze uthumele umyalezo ngqo manje!',


      'tutorial_badge_direct_chat': 'INGXOXO EQONDILE 💬',


      'skip_btn': 'Yeqa',


      'next_btn': 'Okulandelayo ➡️',


      'got_it_btn': 'Kuzwile! Ake Siqale 🚀',


      'total_users': 'Bonke Abasebenzisi',


      'verified_accounts': 'Ama-akhawunti Aqinisekisiwe',


      'pro_subscribers': 'Amalungu e-Pro 👑',


      'search_users_placeholder': 'Sesha ngegama, i-imeyili, idolobha...',


      'admin_restricted_title': 'Ukufinyelela Okukhawulelwe kuka-Admin 🛡️',


      'admin_restricted_desc': 'Le ndawo eyabaphathi bohlelo kuphela. Sicela ungene nge-akhawunti ka-Super Admin.',


      'go_to_login': 'Iya ku-Login ka-Admin',


      'welcome_admin': 'Siyakwamukela',


      'platform_admin_desc': 'Umphathi Omkhulu we-SparkMatch',


      'start_support_chat': 'Qala Ingxoxo Yokusekela 💬',


      'downgrade_free': 'Buyisela ku-Free 🔻',


      'grant_badge': 'Nikeza Ibheji ⭐',


      'remove_badge': 'Susa Ibheji ⭐',


      'delete_user_confirm': 'Uqinisekile ukuthi ufuna ukususa lo msebenzisi?',


      'delete_permanent': 'Sula Unomphela 🗑️',


      'confirm_action': 'Qinisekisa Isenzo',


      'deleting_account_progress': 'Kususwa i-akhawunti nedatha unomphela...',


      'account_deleted_success': 'I-akhawunti yakho isuswe ngempumelelo.',


      'photos_title': 'Izithombe',


      'logout_title': 'Phuma Ku-akhawunti',


      'notif_body_cultural': 'Thola abantu ababelana ngamasiko akho nezintshisekelo.',


      'notif_title_tip': '✨ Ithiphu Losuku!',


      'notif_body_tip': 'Faka izithombe ezintsha ezinhle ukuze uthole ama-matches aphindwe kathathu!',


        },
    'xh': {
      'app_name': 'SparkMatch',


      'tagline': 'Apho uthando lokwenene luqala khona 🌍✨',


      'get_started': 'Qala Ngoku 🚀',


      'already_have_account': 'Sendine-akhawunti • Ngena 🔑',


      'sign_in': 'Ngena',


      'sign_up': 'Bhalisa',


      'create_account': 'Yenza I-akhawunti',


      'welcome_back': 'Wamkelekile kwakhona',


      'email_address': 'Idilesi Ye-imeyile',


      'password': 'Iphasiwedi',


      'phone_number': 'Inombolo Yomnxeba',


      'enter_phone': 'Nceda ufake inombolo yomnxeba esebenzayo.',


      'send_code': 'Thumela Ikhowudi Ye-SMS',


      'verify_code': 'Qinisekisa Ikhowudi',


      'no_account_yet': 'Awukabi nayo i-akhawunti?',


      'choose_country': 'Khetha Ilizwe Lakho 📍',


      'choose_country_sub': 'Khetha apho ukho khona ukuze ufumane abantu abakufuphi nawe okanye ehlabathini lonke.',


      'search_country': 'Khangela ilizwe...',


      'select_city': 'Khetha Isixeko 🏙️',


      'choose_language': 'Khetha Ulwimi 🌐',


      'choose_language_sub': 'Khetha ulwimi ofuna ukulusebenzisa ku-SparkMatch.',


      'gender_title': 'Sixelele Ngawe 👤',


      'i_am_a': 'Ndingu...',


      'looking_for': 'Ndifuna...',


      'man': 'Indoda 👨',


      'woman': 'Umfazi 👩',


      'non_binary': 'Omnye 🌈',


      'looking_men': 'Amadoda 👨',


      'looking_women': 'Abafazi 👩',


      'looking_everyone': 'Bonke 👥',


      'continue_btn': 'Qhubeka ➡️',


      'back_btn': 'Emva',


      'cancel': 'Rhoxisa',


      'confirm': 'Qinisekisa',


      'account_setup': 'I-akhawunti Nokhuseleko 🔐',


      'profile_details': 'Iprofayili Yakho ✨',


      'first_name': 'Igama Lokuqala',


      'age_label': 'Ubudala (18+)',


      'years_old': 'iminyaka',


      'age_required_error': 'Kufuneka ube neminyaka eyi-18 ubuncinane ukujoyina i-SparkMatch.',


      'filters_title': 'Iifilitha Zokukhangela 🔍',


      'global_mode': 'Imowudi Yehlabathi Lonke 🌍',


      'global_mode_sub': 'Fumana abantu abavela kuwo onke amazwe',


      'age_range': 'Ubudala',


      'distance': 'Umgama Omkhulu',


      'relationship_goals': 'Iinjongo Zothando',


      'interests_hobbies': 'Izinto Ozithandayo',


      'verified_only': 'Iiprofayili Eziqinisekisiweyo Kuphela ✨',


      'verified_only_sub': 'Bonisa kuphela abasebenzisi abaqinisekisiweyo',


      'online_now': 'I-intanethi Ngoku 🟢',


      'online_now_sub': 'Bonisa abasebenzisi abakhoyo ngoku',


      'apply_filters': 'Faka Iifilitha 🚀',


      'reset_filters': 'Cwangcisa Kwakhona',


      'settings_title': 'Iisetingi Nezinto Ozikhethayo ⚙️',


      'pro_active': 'I-SparkMatch Pro Iyasebenza 👑',


      'pro_free': 'I-akhawunti Yasimahla',


      'pro_perks_subtitle': 'Ii-swipe Ezingapheliyo & Ipaspoti Yehlabathi',


      'free_swipes_left': 'Kusele ii-swipe ezi-5 simahla namhlanje',


      'manage': 'Lawula',


      'upgrade_pro': 'Phucula i-Pro',


      'language_region': 'Ulwimi Nengingqi 🌍',


      'looking_for_title': 'Ndifuna (Abo ndifuna ukudibana nabo) 👥',


      'women': 'Abafazi 👩',


      'men': 'Amadoda 👨',


      'everyone': 'Bonke 👥',


      'search_radius': 'Umgama Wokukhangela',


      'age_range_preferred': 'Ubudala Obukhethwayo',


      'push_notifications': 'Izaziso',


      'notification_center': 'Iziko Lezaziso',


      'notification_center_sub': 'Jonga imbali yezinto ozithandayo, ukuhlangana nemiyalezo',


      'new_matches': 'Abantu Abatsha Ohlangene Nabo',


      'new_matches_sub': 'Fumana isaziso xa umntu ekuthanda okanye nihlangana',


      'new_messages': 'Imiyalezo Emitsha',


      'new_messages_sub': 'Fumana isaziso xa ufumana umyalezo',


      'account_management': 'Ulawulo Lwe-akhawunti',


      'pause_account': 'Misa I-akhawunti Okwexeshana',


      'pause_account_sub': 'Fihla iprofayili yakho okwexeshana',


      'logout': 'Phuma Kwi-akhawunti',


      'delete_account': 'Cima I-akhawunti Ngokusisigxina',


      'delete_account_confirm': 'Uqinisekile ukuba ufuna ukucima i-akhawunti yakho ngokusisigxina?',


      'admin_panel': 'Iphaneli Yolawulo (Admin) 👑',


      'admin_manual_pro': 'Yenza i-Pro Isebenze Ngesandla (Admin)',


      'chat': 'Ncokola',


      'messages': 'Imiyalezo',


      'notifications': 'Izaziso',


      'profile': 'Iprofayili',


      'discovery': 'Khangela Abantu',


      'likes_you': 'Abakuthandayo',


      'choose_on_map': 'Khetha Emapini 🗺️',


      'refresh_discovery': 'Hlaziya 🔄',


      'no_profiles_found': 'Akukho ziprofayili zifunyenweyo 🌍',


      'try_global_mode': 'Zama ukutshintshela kwiMowudi Yehlabathi Lonke.\\nYabelana nge-SparkMatch nabahlobo! 🚀✨',


      'view_profile': 'Jonga Iprofayili',


      'cat_recommended': '🌟 Ezicetyiswayo',


      'cat_goals': '🎯 Iinjongo Ezifanayo',


      'cat_interests': '✨ Izinto Ezifanayo',


      'cat_community': '🌍 Uluntu Olufanayo',


      'start_chat': 'Ncokola',


      'searching_profiles': 'Kukhangelwa iiprofayili zakho...',


      'super_admin_banner': 'I-akhawunti ye-Super Admin Iyasebenza 👑 • Ukufikelela Kwe-Pro Kwaphakade',


      'pro_active_banner': 'I-SparkMatch Pro Iyasebenza ⭐ • Ii-swipe Ezingapheliyo & Ipaspoti Yehlabathi',


      'trial_mode_banner': 'Imowudi Yovavanyo Yasimahla ({days}d) ⏳ • Hlola i-SparkMatch Ngokupheleleyo',


      'free_mode_banner': 'I-akhawunti Yasimahla • Phucula kwi-Pro ukuze ufumane ii-swipe ezingapheliyo',


      'keys_legend': 'Amaqhosha: ⬅️ Gqitha  •  ⬆️ Super  •  ➡️ Thanda  •  Space Buyisela',


      'back_to_discovery': 'Buyela Ekukhangeleni',


      'matches_and_chats': 'Abahlangene & Iincoko',


      'no_matches_yet': 'Akukho bafundi batsha okwangoku',


      'explore_profiles': 'Hlola Iiprofayili',


      'explore_profiles_sub': 'Qhubeka uhlola iiprofayili ukufumana unxibelelwano lokwenene naphi na ehlabathini! 🌍✨',


      'active_chats': 'Iincoko Ezisebenzayo',


      'no_chats_yet': 'Azikho iincoko okwangoku',


      'no_chats_sub': 'Xa udibene nomntu, imiyalezo yakho iya kuvela apha!',


      'my_profile': 'Iprofayili Yam',


      'edit_profile': 'Hlela Iprofayili',


      'save_profile': 'Gcina Iprofayili',


      'save_changes': 'Gcina Utshintsho Lweprofayili',


      'my_bio': 'I-Bio Yam',


      'about_me': 'Ngam',


      'not_for_me': 'Hayi Mna',


      'dealbreakers': 'Izinto Ezingavumelekanga 🚫',


      'profile_photos': 'Iifoto Zeprofayili',


      'upload_photo': 'Faka Ifoto',


      'photo_main': '⭐ Eyona Foto',


      'photo_added_success': 'Ifoto entsha yongezwe kwaye yagcinwa ngempumelelo! 🎉',


      'profile_saved_success': 'Iprofayili ihlaziywe kwaye yagcinwa ngempumelelo! 💾✨',


      'name_empty_error': 'Igama alinakuba lilize.',


      'type_message': 'Bhala umyalezo...',


      'offline': 'Ayikho kwi-intanethi',


      'online': 'I-intanethi',


      'chat_started': 'Incoko iqalile',


      'verified_member': 'Ilungu Eliqinisekisiweyo ✨',


      'super_admin': 'I-Super Admin 👑',


      'its_a_match': 'Nidibene! 🎉',


      'send_spark_msg': 'Thumela Umyalezo we-Spark 💬',


      'keep_swiping': 'Qhubeka Nokukhangela',


      'gesture_guide': 'Isikhokelo Sezandla',


      'step': 'Inyathelo',


      'swipe_right_title': 'Tshayela Ekunene',


      'swipe_right_desc': 'Unomdla? Tshayela ekunene ukuze uthande. Ukuba naye uyakuthanda, yi-Match! ❤️',


      'tutorial_badge_like': 'THANDA ➡️',


      'swipe_left_title': 'Tshayela Ekhohlo',


      'swipe_left_desc': 'Ayinguye uhlobo lwakho? Tshayela ekhohlo ukuze udlulele kwelandelayo. ✖️',


      'tutorial_badge_pass': '⬅️ GQITHA',


      'swipe_up_title': 'Tshayela Phezulu',


      'swipe_up_desc': 'Ufuna ukwazi ngakumbi? Tshayela phezulu ukuze ubone zonke iifoto ne-bio! 📜',


      'tutorial_badge_view_profile': '⬆️ BONA IPROFAYILI EPHELELEYO',


      'chat_connect_title': 'Ncokola & Qhagamshela 💬',


      'chat_connect_desc': 'Awufuni ukulinda i-match? Cofa Ncokola ukuze uthumele umyalezo ngqo ngoku!',


      'tutorial_badge_direct_chat': 'INGXOXO ENGQONDOLEKILEYO 💬',


      'skip_btn': 'Tsiba',


      'next_btn': 'Elandelayo ➡️',


      'got_it_btn': 'Ndivile! Masiqalise 🚀',


      'total_users': 'Babonke Abasebenzisi',


      'verified_accounts': 'Ii-akhawunti Eziqinisekisiweyo',


      'pro_subscribers': 'Amalungu e-Pro 👑',


      'search_users_placeholder': 'Khangela ngegama, i-imeyile, isixeko...',


      'admin_restricted_title': 'Ufikelelo Oluthintelweyo luka-Admin 🛡️',


      'admin_restricted_desc': 'Le ndawo yeyabalawuli benkqubo kuphela. Nceda ungene nge-akhawunti ka-Super Admin.',


      'go_to_login': 'Yiya kwi-Login ka-Admin',


      'welcome_admin': 'Wamkelekile',


      'platform_admin_desc': 'Umlawuli Omkhulu we-SparkMatch',


      'start_support_chat': 'Qala Ingxoxo Yenkxaso 💬',


      'downgrade_free': 'Buyisela ku-Free 🔻',


      'grant_badge': 'Nika Ibheji ⭐',


      'remove_badge': 'Susa Ibheji ⭐',


      'delete_user_confirm': 'Uqinisekile ukuba ufuna ukucima lo msebenzisi?',


      'delete_permanent': 'Cima Ngokusisigxina 🗑️',


      'confirm_action': 'Qinisekisa Isenzo',


      'deleting_account_progress': 'Kucinywa i-akhawunti nedatha ngokusisigxina...',


      'account_deleted_success': 'I-akhawunti yakho icinywe ngempumelelo.',


      'photos_title': 'Iifoto',


      'logout_title': 'Phuma Kwi-akhawunti',


      'notif_body_cultural': 'Fumana abantu ababelana ngenkcubeko yakho kunye nezinto ozithandayo.',


      'notif_title_tip': '✨ Icebiso Losuku!',


      'notif_body_tip': 'Faka iifoto ezintsha ezintle ukuze ufumane ii-matches eziphindaphindwe kathathu!',


        },
    'af': {
      'app_name': 'SparkMatch',


      'tagline': 'Waar ware vonke ware konneksies skep 🌍✨',


      'get_started': 'Begin Nou 🚀',


      'already_have_account': 'Het reeds \'n rekening • Teken In 🔑',


      'sign_in': 'Teken In',


      'sign_up': 'Registreer',


      'create_account': 'Skep Jou Rekening',


      'welcome_back': 'Welkom terug',


      'email_address': 'E-posadres',


      'password': 'Wagwoord',


      'phone_number': 'Telefoonnommer',


      'enter_phone': 'Voer asseblief \'n geldige telefoonnommer in.',


      'send_code': 'Stuur SMS-kode',


      'verify_code': 'Verifieer Kode',


      'no_account_yet': 'Het jy nog nie \'n rekening nie?',


      'choose_country': 'Kies Jou Land / Streek 📍',


      'choose_country_sub': 'Kies waar jy woon om pasmaats naby of wêreldwyd te vind.',


      'search_country': 'Soek land...',


      'select_city': 'Kies Stad / Gebied 🏙️',


      'choose_language': 'Kies Toepassings-taal 🌐',


      'choose_language_sub': 'Kies die taal wat jy in SparkMatch wil gebruik.',


      'gender_title': 'Vertel Ons Van Jouself 👤',


      'i_am_a': 'Ek is \'n...',


      'looking_for': 'Op soek na...',


      'man': 'Man 👨',


      'woman': 'Vrou 👩',


      'non_binary': 'Nie-binêr / Ander 🌈',


      'looking_men': 'Mans 👨',


      'looking_women': 'Vroue 👩',


      'looking_everyone': 'Almal 👥',


      'continue_btn': 'Gaan Voort ➡️',


      'back_btn': 'Terug',


      'cancel': 'Kanselleer',


      'confirm': 'Bevestig',


      'account_setup': 'Rekening & Sekuriteit 🔐',


      'profile_details': 'Profielbesonderhede ✨',


      'first_name': 'Voornaam',


      'age_label': 'Ouderdom (18+)',


      'years_old': 'jaar',


      'age_required_error': 'Jy moet ten minste 18 jaar oud wees om by SparkMatch aan te sluit.',


      'filters_title': 'Ontdekkingsfilters 🔍',


      'global_mode': 'Wêreldwye Modus (Globaal) 🌍',


      'global_mode_sub': 'Ontdek enkellopendes van alle lande',


      'age_range': 'Ouderdomsgroep',


      'distance': 'Maksimum Afstand',


      'relationship_goals': 'Verhoudingsdoelwitte',


      'interests_hobbies': 'Belangstellings & Passies',


      'verified_only': 'Slegs Geverifieerde Profiele ✨',


      'verified_only_sub': 'Wys slegs lede met \'n verifikasiekenteken',


      'online_now': 'Nou Aanlyn 🟢',


      'online_now_sub': 'Wys lede wat nou aktief is',


      'apply_filters': 'Pas Filters Toe 🚀',


      'reset_filters': 'Herstel Alles',


      'settings_title': 'Instellings & Voorkeure ⚙️',


      'pro_active': 'SparkMatch Pro Aktief 👑',


      'pro_free': 'Gratis SparkMatch Rekening',


      'pro_perks_subtitle': 'Onbeperkte Swipes & Globale Paspoort',


      'free_swipes_left': '5 gratis daaglikse swipes oor vandag',


      'manage': 'Bestuur',


      'upgrade_pro': 'Gradeer Op na Pro',


      'language_region': 'Taal & Streek 🌍',


      'looking_for_title': 'Op Soek Na (Wie ek wil ontmoet) 👥',


      'women': 'Vroue 👩',


      'men': 'Mans 👨',


      'everyone': 'Almal 👥',


      'search_radius': 'Soekradius',


      'age_range_preferred': 'Voorkeur Ouderdomsgroep',


      'push_notifications': 'Stootkennisgewings',


      'notification_center': 'Kennisgewingsentrum',


      'notification_center_sub': 'Bekyk geskiedenis van belangstellings, pasmaats en boodskappe',


      'new_matches': 'Nuwe Pasmaats',


      'new_matches_sub': 'Stel in kennis wanneer iemand van jou hou of pas',


      'new_messages': 'Nuwe Boodskappe',


      'new_messages_sub': 'Stel in kennis wanneer jy boodskappe ontvang',


      'account_management': 'Rekeningbestuur',


      'pause_account': 'Pouseer Rekening',


      'pause_account_sub': 'Versteek jou profiel tydelik van die dek',


      'logout': 'Teken Uit',


      'delete_account': 'Vee Rekening Permanent Uit',


      'delete_account_confirm': 'Is jy seker jy wil jou rekening permanent uitvee?',


      'admin_panel': 'Super Admin Beheerpaneel 👑',


      'admin_manual_pro': 'Aktiveer Pro Handmatig (Admin)',


      'chat': 'Gesels',


      'messages': 'Boodskappe',


      'notifications': 'Kennisgewings',


      'profile': 'Profiel',


      'discovery': 'Ontdekking',


      'likes_you': 'Hou van Jou',


      'choose_on_map': 'Kies op Kaart 🗺️',


      'refresh_discovery': 'Verfris Ontdekking 🔄',


      'no_profiles_found': 'Geen profiele gevind met hierdie filters nie 🌍',


      'try_global_mode': 'Probeer oorskakel na Wêreldwye Modus of pas jou filters aan.\\nDeel SparkMatch met vriende vir nuwe konneksies! 🚀✨',


      'view_profile': 'Bekyk Profiel',


      'cat_recommended': '🌟 Aanbeveel',


      'cat_goals': '🎯 Dieselfde Doelwitte',


      'cat_interests': '✨ Soortgelyke Belangstellings',


      'cat_community': '🌍 Dieselfde Gemeenskap',


      'start_chat': 'Gesels',


      'searching_profiles': 'Soek tans profiele vir jou...',


      'super_admin_banner': 'Super Admin Rekening Aktief 👑 • Lewenslange Pro-toegang',


      'pro_active_banner': 'SparkMatch Pro Aktief ⭐ • Onbeperkte Swipes & Globale Paspoort',


      'trial_mode_banner': 'Gratis Proeftydperk ({days}d) ⏳ • Verken SparkMatch met Volle Toegang',


      'free_mode_banner': 'Gratis Rekening • Gradeer op na Pro vir Onbeperkte Swipes',


      'keys_legend': 'Sleutels: ⬅️ Slaan oor  •  ⬆️ Super  •  ➡️ Hou van  •  Spasiebalk Ontdoen',


      'back_to_discovery': 'Terug na Ontdekking',


      'matches_and_chats': 'Pasmaats & Gesprekke',


      'no_matches_yet': 'Nog geen nuwe pasmaats nie',


      'explore_profiles': 'Verken Profiele',


      'explore_profiles_sub': 'Hou aan om profiele te verken om opregte konneksies oral in die wêreld te vind! 🌍✨',


      'active_chats': 'Aktiewe Gesprekke',


      'no_chats_yet': 'Nog geen gesprekke nie',


      'no_chats_sub': 'Wanneer jy \'n pasmaat kry, sal jou boodskappe hier verskyn!',


      'my_profile': 'My Profiel',


      'edit_profile': 'Wysig Profiel',


      'save_profile': 'Stoor Profiel',


      'save_changes': 'Stoor Profiel Wysigings',


      'my_bio': 'My Biografie',


      'about_me': 'Oor My',


      'not_for_me': 'Nie vir my nie',


      'dealbreakers': 'Ononderhandelbaar 🚫',


      'profile_photos': 'Profielfoto\'s',


      'upload_photo': 'Laai Foto Op',


      'photo_main': '⭐ Hooffoto',


      'photo_added_success': 'Nuwe foto suksesvol bygevoeg en gestoor! 🎉',


      'profile_saved_success': 'Profiel suksesvol opgedateer en gestoor! 💾✨',


      'name_empty_error': 'Naam kan nie leeg wees nie.',


      'type_message': 'Tik \'n boodskap...',


      'offline': 'Vanlyn',


      'online': 'Aanlyn',


      'chat_started': 'Gesprek begin',


      'verified_member': 'Geverifieerde Lid ✨',


      'super_admin': 'Super Admin 👑',


      'its_a_match': "Dis 'n Pasmaat! 🎉",
      'send_spark_msg': 'Stuur \'n Spark-boodskap 💬',


      'keep_swiping': 'Hou aan Verken',


      'gesture_guide': 'Gebaargids',


      'step': 'Stap',


      'swipe_right_title': 'Vee Na Regs',


      'swipe_right_desc': 'Stel jy belang? Vee na regs om van te hou. As hulle ook van jou hou, is dit \'n Match! ❤️',


      'tutorial_badge_like': 'HOU VAN ➡️',


      'swipe_left_title': 'Vee Na Links',


      'swipe_left_desc': 'Nie jou tipe nie? Vee na links om maklik na die volgende profiel te gaan. ✖️',


      'tutorial_badge_pass': '⬅️ SLAAN OOR',


      'swipe_up_title': 'Vee Opwaarts',


      'swipe_up_desc': 'Wil jy meer weet? Vee opwaarts of tik Bekyk Profiel om foto\'s en bio te sien! 📜',


      'tutorial_badge_view_profile': '⬆️ BEKYK VOLLE PROFIEL',


      'chat_connect_title': 'Gesels & Koppel 💬',


      'chat_connect_desc': 'Wil jy nie wag vir \'n match nie? Tik Gesels om dadelik \'n direkte boodskap te stuur!',


      'tutorial_badge_direct_chat': 'DIREKTE KLETSSERIE 💬',


      'skip_btn': 'Slaan oor',


      'next_btn': 'Volgende ➡️',


      'got_it_btn': 'Verstaan! Kom ons begin 🚀',


      'total_users': 'Totale Gebruikers',


      'verified_accounts': 'Geverifieerde Rekeninge',


      'pro_subscribers': 'Pro-intekenare 👑',


      'search_users_placeholder': 'Soek volgens naam, e-pos, stad of land...',


      'admin_restricted_title': 'Beperkte Super Admin Toegang 🛡️',


      'admin_restricted_desc': 'Hierdie area is slegs vir stelseladministrateurs. Meld asseblief aan met \'n Super Admin-rekening.',


      'go_to_login': 'Gaan na Super Admin Aantekening',


      'welcome_admin': 'Welkom',


      'platform_admin_desc': 'Super Admin van SparkMatch-platform',


      'start_support_chat': 'Begin Ondersteuningsklets 💬',


      'downgrade_free': 'Gradeer af na Gratis Vlak 🔻',


      'grant_badge': 'Ken Kenteken toe ⭐',


      'remove_badge': 'Verwyder Kenteken ⭐',


      'delete_user_confirm': 'Is jy seker jy wil hierdie gebruiker van Firestore verwyder?',


      'delete_permanent': 'Vee Permanent Uit 🗑️',


      'confirm_action': 'Bevestig Aksie',


      'deleting_account_progress': 'Rekening en data word permanent uitgevee...',


      'account_deleted_success': 'Jou rekening en data is suksesvol uitgevee.',


      'photos_title': 'Foto\'s',


      'logout_title': 'Teken Uit',


      'notif_body_cultural': 'Ontdek enkellopendes wat jou kultuur en passies deel.',


      'notif_title_tip': '✨ Wenk van die Dag!',


      'notif_body_tip': 'Voeg nuwe goeie foto’s by om jou pasmaattempo te verdrievoudig!',


        },
    'sn': {
      'app_name': 'SparkMatch',


      'tagline': 'Apo rudo rwechokwadi runotangira 🌍✨',


      'get_started': 'Tanga Izvozvi 🚀',


      'already_have_account': 'Wagara uine account • Pinda 🔑',


      'sign_in': 'Pinda',


      'sign_up': 'Bhalisa',


      'create_account': 'Gadzira Account Yako',


      'welcome_back': 'Wauya zvakare',


      'email_address': 'Email Address',


      'password': 'Pasiwedi',


      'phone_number': 'Nhamba yeRunhare',


      'enter_phone': 'Ndapota isa nhamba yerunhare inoshanda.',


      'send_code': 'Tumira SMS Code',


      'verify_code': 'Ongorora Code',


      'no_account_yet': 'Hausati wava neaccount?',


      'choose_country': 'Sarudza Nyika Yako 📍',


      'choose_country_sub': 'Sarudza kwaunogara kuti uwane vanhu vari pedyo newe kana pasi rese.',


      'search_country': 'Tsvaga nyika...',


      'select_city': 'Sarudza Guta 🏙️',


      'choose_language': 'Sarudza Mutauro weApp 🌐',


      'choose_language_sub': 'Sarudza mutauro waunoda kushandisa muSparkMatch.',


      'gender_title': 'Tiudze Nezvewe 👤',


      'i_am_a': 'Ndiri...',


      'looking_for': 'Ndiri kutsvaga...',


      'man': 'Murume 👨',


      'woman': 'Mukadzi 👩',


      'non_binary': 'Mumwe 🌈',


      'looking_men': 'Varume 👨',


      'looking_women': 'Vakadzi 👩',


      'looking_everyone': 'Vese 👥',


      'continue_btn': 'Enderera Mberi ➡️',


      'back_btn': 'Dzokera',


      'cancel': 'Kanzura',


      'confirm': 'Simbisa',


      'account_setup': 'Account & Kuchengeteka 🔐',


      'profile_details': 'Zvese Nezve Profile ✨',


      'first_name': 'Zita Rokutanga',


      'age_label': 'Zera (18+)',


      'years_old': 'makore',


      'age_required_error': 'Unofanira kunge uine makore 18 zvichikwira kuti ubatane neSparkMatch.',


      'filters_title': 'Mafirota eKutsvaga 🔍',


      'global_mode': 'Pasi Rese Mode 🌍',


      'global_mode_sub': 'Wana vanhu vanobva mumatunhu ese epasi',


      'age_range': 'Zera',


      'distance': 'Chinhambwe Chikuru',


      'relationship_goals': 'Zvinangwa zveHukama',


      'interests_hobbies': 'Zvaunofarira',


      'verified_only': 'MaProfile Akasimbiswa Chete ✨',


      'verified_only_sub': 'Ratidza nhengo dzakasimbiswa chete',


      'online_now': 'Aripo Izvozvi 🟢',


      'online_now_sub': 'Ratidza nhengo dziripo panguva ino',


      'apply_filters': 'Shandisa Mafirota 🚀',


      'reset_filters': 'Dzokera Pakutanga',


      'settings_title': 'Zvigadziriso & Sarudzo ⚙️',


      'pro_active': 'SparkMatch Pro Inoshanda 👑',


      'pro_free': 'Yemahara Account',


      'pro_perks_subtitle': 'MaSwipe Asingaperi & Passport yePasi Rese',


      'free_swipes_left': 'Kwasara maSwipe 5 emahara nhasi',


      'manage': 'Bata / Gadzirisa',


      'upgrade_pro': 'Simudzira kuPro',


      'language_region': 'Mutauro & Dunhu 🌍',


      'looking_for_title': 'Zvandinotsvaga (Vandinoda kusangana navo) 👥',


      'women': 'Vakadzi 👩',


      'men': 'Varume 👨',


      'everyone': 'Vese 👥',


      'search_radius': 'Chinhambwe cheKutsvaga',


      'age_range_preferred': 'Zera Raunofarira',


      'push_notifications': 'Zviziviso',


      'notification_center': 'Nzvimbo yeZviziviso',


      'notification_center_sub': 'Ona nhoroondo yezvido, machisi nemameseji',


      'new_matches': 'Vanhu Vatsva Munosangana Navo',


      'new_matches_sub': 'Ziviswa kana mumwe munhu akuda kana mukasangana',


      'new_messages': 'Mameseji Matsva',


      'new_messages_sub': 'Ziviswa kana wawana mameseji matsva',


      'account_management': 'Kutungamira Account',


      'pause_account': 'Misa Account Kwenguva Diki',


      'pause_account_sub': 'Viga profile yako kwenguva diki',


      'logout': 'Buda muAccount',


      'delete_account': 'Dzima Account zvachose',


      'delete_account_confirm': 'Une chokwadi chekuti unoda kudzima account yako zvachose?',


      'admin_panel': 'Super Admin Dashboard 👑',


      'admin_manual_pro': 'Shandisa Pro neChanza (Admin)',


      'chat': 'Taura',


      'messages': 'Mameseji',


      'notifications': 'Zviziviso',


      'profile': 'Profile',


      'discovery': 'Tsvaga Vanhu',


      'likes_you': 'Vanokuda',


      'choose_on_map': 'Sarudza paMepu 🗺️',


      'refresh_discovery': 'Zorodza 🔄',


      'no_profiles_found': 'Hapana maprofile awanikwa 🌍',


      'try_global_mode': 'Edza kuchinja kuPasi Rese Mode kana kugadzirisa mafirota.\\nGoverana SparkMatch neshamwari dzedu! 🚀✨',


      'view_profile': 'Ona Profile',


      'cat_recommended': '🌟 Zvinokurudzirwa',


      'cat_goals': '🎯 Zvinangwa Zvakafanana',


      'cat_interests': '✨ Zvido Zvakafanana',


      'cat_community': '🌍 Nharaunda Imwe Chete',


      'start_chat': 'Taura',


      'searching_profiles': 'Kutsvaga maprofile ako...',


      'super_admin_banner': 'Super Admin Account Inoshanda 👑 • Pro yeHupenyu Hwese',


      'pro_active_banner': 'SparkMatch Pro Inoshanda ⭐ • MaSwipe Asingaperi & Passport yePasi Rese',


      'trial_mode_banner': 'Kuedza Kwemahara ({days}d) ⏳ • Shandisa SparkMatch Zvakazara',


      'free_mode_banner': 'Yemahara Account • Simudzira kuPro kuti uwane maSwipe asingaperi',


      'keys_legend': 'Makiyi: ⬅️ Darika  •  ⬆️ Super  •  ➡️ Farira  •  Space Dzosa',


      'back_to_discovery': 'Dzokera kuKutsvaga',


      'matches_and_chats': 'Machisi & Hurukuro',


      'no_matches_yet': 'Hapana machisi matsva parizvino',


      'explore_profiles': 'Tsvaga Maprofile',


      'explore_profiles_sub': 'Ramba uchitsvaga maprofile kuti uwane shamwari dzechokwadi chero kupi pasi rese! 🌍✨',


      'active_chats': 'Hurukuro Dziripo',


      'no_chats_yet': 'Hapana hurukuro parizvino',


      'no_chats_sub': 'Kana wawana Match nemumwe munhu, mameseji ako achaonekwa pano!',


      'my_profile': 'Profile Yangu',


      'edit_profile': 'Gadzirisa Profile',


      'save_profile': 'Chengetedza Profile',


      'save_changes': 'Chengetedza Zvachinjwa',


      'my_bio': 'Bio Yangu',


      'about_me': 'Nezvangu',


      'not_for_me': 'Kwete Ini',


      'dealbreakers': 'Zvisingatenderwe 🚫',


      'profile_photos': 'Mapikicha eProfile',


      'upload_photo': 'Isa Pikicha',


      'photo_main': '⭐ Pikicha Huru',


      'photo_added_success': 'Pikicha itsva yaiswa uye yachengetedzwa! 🎉',


      'profile_saved_success': 'Profile yagadziriswa uye yachengetedzwa zvakanaka! 💾✨',


      'name_empty_error': 'Zita harifaniri kusiya risina chinhu.',


      'type_message': 'Nyora meseji...',


      'offline': 'Haasi pa-inthaneti',


      'online': 'Ari pa-inthaneti',


      'chat_started': 'Hurukuro yatanga',


      'verified_member': 'Nhengo Yakasimbiswa ✨',


      'super_admin': 'Super Admin 👑',


      'its_a_match': 'Mawirirana (Match)! 🎉',


      'send_spark_msg': 'Tumira Spark Message 💬',


      'keep_swiping': 'Ramba Uchitsvaga',


      'gesture_guide': 'Gwaro Remasainji',


      'step': 'Nhanho',


      'swipe_right_title': 'Svetera Kurudyi',


      'swipe_right_desc': 'Unofarira here? Svetera kurudyi kudiwa. Kana vachikudawo, iMatch! ❤️',


      'tutorial_badge_like': 'DIWA ➡️',


      'swipe_left_title': 'Svetera Kuruboshwe',


      'swipe_left_desc': 'Haisi sarudzo yako? Svetera kuruboshwe kuti uende pane inotevera. ✖️',


      'tutorial_badge_pass': '⬅️ PFURA',


      'swipe_up_title': 'Svetera Kumusoro',


      'swipe_up_desc': 'Unoda kuziva zvakawanda? Svetera kumusoro kuti uone mapikicha ese nebio! 📜',


      'tutorial_badge_view_profile': '⬆️ ONA PROFILE YESE',


      'chat_connect_title': 'Taura & Batana 💬',


      'chat_connect_desc': 'Haudire kumirira match? Dzvanya Taura kuti utange mameseji izvozvi!',


      'tutorial_badge_direct_chat': 'CHAT YAKANANGA 💬',


      'skip_btn': 'Pfura',


      'next_btn': 'Zvinotevera ➡️',


      'got_it_btn': 'Ndanzwisisa! Handei 🚀',


      'total_users': 'Vese Vanoshandisa',


      'verified_accounts': 'Account Dzakasimbiswa',


      'pro_subscribers': 'Vanyoresi vePro 👑',


      'search_users_placeholder': 'Tsvaga nezita, email, guta kana nyika...',


      'admin_restricted_title': 'Nzvimbo yeSuper Admin Chete 🛡️',


      'admin_restricted_desc': 'Nzvimbo iyi ndeyevatariri vechirongwa chete. Ndapota pinda neSuper Admin account.',


      'go_to_login': 'Enda kuLogin yeAdmin',


      'welcome_admin': 'Tigashire',


      'platform_admin_desc': 'Super Admin weSparkMatch',


      'start_support_chat': 'Tanga Chat yeKubatsirwa 💬',


      'downgrade_free': 'Dzosera kuFree 🔻',


      'grant_badge': 'Ipa Badge ⭐',


      'remove_badge': 'Bvisa Badge ⭐',


      'delete_user_confirm': 'Une chokwadi chekuti unoda kudzima mushandisi uyu?',


      'delete_permanent': 'Dzima Zvachose 🗑️',


      'confirm_action': 'Simbisa Zvakaitwa',


      'deleting_account_progress': 'Kudzima account nedata zvachose...',


      'account_deleted_success': 'Account yako yakadzimwa zvinobudirira.',


      'photos_title': 'Mapikicha',


      'logout_title': 'Buda muAccount',


      'notif_body_cultural': 'Wana vanhu vanogoverana tsika newe nezvido zvako.',


      'notif_title_tip': '✨ Zano reZuva!',


      'notif_body_tip': 'Isa mapikicha matsva akanaka kuti uwane ma-matches akapetwa katatu!',


        },
    'sw': {
      'app_name': 'SparkMatch',


      'tagline': 'Mahali ambapo cheche za kweli huunda uhusiano halisi 🌍✨',


      'get_started': 'Anza Sasa 🚀',


      'already_have_account': 'Tayari nina akaunti • Ingia 🔑',


      'sign_in': 'Ingia',


      'sign_up': 'Jisajili',


      'create_account': 'Unda Akaunti Yako',


      'welcome_back': 'Karibu tena',


      'email_address': 'Barua Pepe',


      'password': 'Nenosiri',


      'phone_number': 'Nambari ya Simu',


      'enter_phone': 'Tafadhali weka nambari sahihi ya simu.',


      'send_code': 'Tuma Nambari ya SMS',


      'verify_code': 'Thibitisha Nambari',


      'no_account_yet': 'Huna akaunti bado?',


      'choose_country': 'Chagua Nchi Yako 📍',


      'choose_country_sub': 'Chagua mahali unapoishi ili kupata wachumba walio karibu au kote duniani.',


      'search_country': 'Tafuta nchi...',


      'select_city': 'Chagua Jiji / Eneo 🏙️',


      'choose_language': 'Chagua Lugha ya Programu 🌐',


      'choose_language_sub': 'Chagua lugha unayopendelea kutumia ndani ya SparkMatch.',


      'gender_title': 'Tuambie Kuhusu Wewe 👤',


      'i_am_a': 'Mimi ni...',


      'looking_for': 'Natafuta...',


      'man': 'Mwanaume 👨',


      'woman': 'Mwanamke 👩',


      'non_binary': 'Mwingine 🌈',


      'looking_men': 'Wanaume 👨',


      'looking_women': 'Wanawake 👩',


      'looking_everyone': 'Wote 👥',


      'continue_btn': 'Endelea ➡️',


      'back_btn': 'Nyuma',


      'cancel': 'Ghairi',


      'confirm': 'Thibitisha',


      'account_setup': 'Akaunti & Usalama 🔐',


      'profile_details': 'Maelezo ya Wasifu ✨',


      'first_name': 'Jina la Kwanza',


      'age_label': 'Umri (18+)',


      'years_old': 'miaka',


      'age_required_error': 'Lazima uwe na umri wa miaka 18 au zaidi kujiunga na SparkMatch.',


      'filters_title': 'Vichungi vya Ugunduzi 🔍',


      'global_mode': 'Hali ya Dunia Nzima 🌍',


      'global_mode_sub': 'Gundua wachumba kutoka nchi zote',


      'age_range': 'Umri',


      'distance': 'Umbali wa Juu',


      'relationship_goals': 'Malengo ya Mahusiano',


      'interests_hobbies': 'Mambo Unayopenda',


      'verified_only': 'Wasifu Uliothibitishwa Tu ✨',


      'verified_only_sub': 'Onyesha wanachama waliothibitishwa pekee',


      'online_now': 'Yuko Mtandaoni Sasa 🟢',


      'online_now_sub': 'Onyesha wanachama wanaotumia sasa',


      'apply_filters': 'Tumia Vichungi 🚀',


      'reset_filters': 'Weka Upya Yote',


      'settings_title': 'Mipangilio & Mapendeleo ⚙️',


      'pro_active': 'SparkMatch Pro Imewashwa 👑',


      'pro_free': 'Akaunti ya Bure ya SparkMatch',


      'pro_perks_subtitle': 'Swipe Zisizo na Kikomo & Pasipoti ya Dunia',


      'free_swipes_left': 'Swipe 5 za bure zimesalia leo',


      'manage': 'Simamia',


      'upgrade_pro': 'Pandisha Daraja hadi Pro',


      'language_region': 'Lugha & Eneo 🌍',


      'looking_for_title': 'Ninachotafuta (Ambao ninataka kukutana nao) 👥',


      'women': 'Wanawake 👩',


      'men': 'Wanaume 👨',


      'everyone': 'Wote 👥',


      'search_radius': 'Kipenyo cha Kutafuta',


      'age_range_preferred': 'Umri Unaopendelea',


      'push_notifications': 'Arifa',


      'notification_center': 'Kituo cha Arifa',


      'notification_center_sub': 'Tazama historia ya mapenzi, mechi na jumbe',


      'new_matches': 'Mechi Mpya',


      'new_matches_sub': 'Pata arifa mtu anapokupenda au mnapolingana',


      'new_messages': 'Ujumbe Mpya',


      'new_messages_sub': 'Pata arifa unapopokea ujumbe mpya',


      'account_management': 'Usimamizi wa Akaunti',


      'pause_account': 'Sitisha Akaunti kwa Muda',


      'pause_account_sub': 'Ficha wasifu wako kwa muda kwenye orodha',


      'logout': 'Toka Kwenye Akaunti',


      'delete_account': 'Futa Akaunti Kabisa',


      'delete_account_confirm': 'Je, una uhakika unataka kufuta akaunti yako kabisa?',


      'admin_panel': 'Dashibodi ya Super Admin 👑',


      'admin_manual_pro': 'Washa Pro kwa Mkono (Admin)',


      'chat': 'Gumzo',


      'messages': 'Ujumbe',


      'notifications': 'Arifa',


      'profile': 'Wasifu',


      'discovery': 'Ugunduzi',


      'likes_you': 'Wanaokupenda',


      'choose_on_map': 'Chagua Kwenye Ramani 🗺️',


      'refresh_discovery': 'Onyesha Upya 🔄',


      'no_profiles_found': 'Hakuna wasifu uliopatikana unaolingana na vichungi 🌍',


      'try_global_mode': 'Jaribu kubadilisha hadi Hali ya Dunia Nzima au kurekebisha vichungi.\\nShiriki SparkMatch na marafiki kwa uhusiano mpya! 🚀✨',


      'view_profile': 'Tazama Wasifu',


      'cat_recommended': '🌟 Iliyopendekezwa',


      'cat_goals': '🎯 Malengo Sawa',


      'cat_interests': '✨ Maslahi Sawa',


      'cat_community': '🌍 Jamii Moja',


      'start_chat': 'Piga Gumzo',


      'searching_profiles': 'Inatafuta wasifu kwa ajili yako...',


      'super_admin_banner': 'Akaunti ya Super Admin Inafanya Kazi 👑 • Ufikiaji wa Pro wa Kudumu',


      'pro_active_banner': 'SparkMatch Pro Inafanya Kazi ⭐ • Swipe Zisizo na Kikomo & Pasipoti ya Dunia',


      'trial_mode_banner': 'Hali ya Majaribio ya Bure ({days}d) ⏳ • Chunguza SparkMatch Kamili',


      'free_mode_banner': 'Akaunti ya Bure • Pandisha daraja hadi Pro kwa swipe zisizo na mwisho',


      'keys_legend': 'Vifungo: ⬅️ Piga Pembeni  •  ⬆️ Super  •  ➡️ Penda  •  Space Tendua',


      'back_to_discovery': 'Rudi Kwenye Ugunduzi',


      'matches_and_chats': 'Mechi & Mazungumzo',


      'no_matches_yet': 'Bado hakuna mechi mpya',


      'explore_profiles': 'Chunguza Wasifu',


      'explore_profiles_sub': 'Endelea kuchunguza wasifu ili kupata miunganisho ya kweli popote duniani! 🌍✨',


      'active_chats': 'Mazungumzo Yanayoendelea',


      'no_chats_yet': 'Bado hakuna mazungumzo',


      'no_chats_sub': 'Unapopata mechi na mtu, jumbe zako zitaonekana hapa!',


      'my_profile': 'Wasifu Wangu',


      'edit_profile': 'Hariri Wasifu',


      'save_profile': 'Hifadhi Wasifu',


      'save_changes': 'Hifadhi Mabadiliko ya Wasifu',


      'my_bio': 'Wasifu Wangu Mfupi',


      'about_me': 'Kuhusu Mimi',


      'not_for_me': 'Sio Mimi',


      'dealbreakers': 'Mambo Yasiyovumilika 🚫',


      'profile_photos': 'Picha za Wasifu',


      'upload_photo': 'Weka Picha',


      'photo_main': '⭐ Picha Kuu',


      'photo_added_success': 'Picha mpya imeongezwa na kuhifadhiwa vizuri! 🎉',


      'profile_saved_success': 'Wasifu umesasishwa na kuhifadhiwa kikamilifu! 💾✨',


      'name_empty_error': 'Jina haliwezi kuwa tupu.',


      'type_message': 'Andika ujumbe...',


      'offline': 'Hayuko Mtandaoni',


      'online': 'Yuko Mtandaoni',


      'chat_started': 'Mazungumzo yameanza',


      'verified_member': 'Mwanachama Aliyeidhinishwa ✨',


      'super_admin': 'Super Admin 👑',


      'its_a_match': 'Ni Mechi! 🎉',


      'send_spark_msg': 'Tuma Ujumbe wa Spark 💬',


      'keep_swiping': 'Endelea Kuchunguza',


      'gesture_guide': 'Mwongozo wa Ishara',


      'step': 'Hatua',


      'swipe_right_title': 'Telezesha Kulia',


      'swipe_right_desc': 'Unavutiwa? Telezesha kulia kumpenda. Akikupenda pia, ni Match! ❤️',


      'tutorial_badge_like': 'PENDA ➡️',


      'swipe_left_title': 'Telezesha Kushoto',


      'swipe_left_desc': 'Si chaguo lako? Telezesha kushoto kuendelea na wasifu mwingine. ✖️',


      'tutorial_badge_pass': '⬅️ PITA',


      'swipe_up_title': 'Telezesha Juu',


      'swipe_up_desc': 'Unataka kujua zaidi? Telezesha juu kuona picha zote na maelezo! 📜',


      'tutorial_badge_view_profile': '⬆️ TAZAMA WASIFU WOTE',


      'chat_connect_title': 'Piga Gumzo & Ungana 💬',


      'chat_connect_desc': 'Hutaki kusubiri match? Bonyeza Piga Gumzo kuanza ujumbe moja kwa moja!',


      'tutorial_badge_direct_chat': 'UJUMBE WA MOJA KWA MOJA 💬',


      'skip_btn': 'Ruka',


      'next_btn': 'Inayofuata ➡️',


      'got_it_btn': 'Nimeelewa! Twende Kwenye Match 🚀',


      'total_users': 'Watumiaji Wote',


      'verified_accounts': 'Akaunti Zilizothibitishwa',


      'pro_subscribers': 'Wanachama wa Pro 👑',


      'search_users_placeholder': 'Tafuta kwa jina, barua pepe, jiji au nchi...',


      'admin_restricted_title': 'Ufikiaji Uliozuiwa wa Super Admin 🛡️',


      'admin_restricted_desc': 'Sehemu hii ni ya wasimamizi wa mfumo pekee. Tafadhali ingia kwa akaunti ya Super Admin.',


      'go_to_login': 'Nenda Kwenye Kuingia kwa Admin',


      'welcome_admin': 'Karibu',


      'platform_admin_desc': 'Super Admin wa Jukwaa la SparkMatch',


      'start_support_chat': 'Anzisha Gumzo la Usaidizi 💬',


      'downgrade_free': 'Shusha hadi Kiwango cha Bure 🔻',


      'grant_badge': 'Toa Beji ⭐',


      'remove_badge': 'Ondoa Beji ⭐',


      'delete_user_confirm': 'Je, una uhakika unataka kumfuta mtumiaji huyu kutoka Firestore?',


      'delete_permanent': 'Futa Kabisa 🗑️',


      'confirm_action': 'Thibitisha Kitendo',


      'deleting_account_progress': 'Inafuta akaunti na data kabisa...',


      'account_deleted_success': 'Akaunti yako na data zimefutwa kikamilifu.',


      'photos_title': 'Picha',


      'logout_title': 'Toka Kwenye Akaunti',


      'notif_body_cultural': 'Gundua watu wanaoshiriki utamaduni na shauku yako.',


      'notif_title_tip': '✨ Kidokezo cha Siku!',


      'notif_body_tip': 'Ongeza picha mpya nzuri kuongeza mechi zako mara tatu!',


        },
    'zh': {
      'notifications_title': '通知 🔔',
      'explore_profiles_btn': '探索个人资料 🚀',
      'mark_all_read': '全部标为已读',
      'clear_all': '清空全部',
      'all_notifs_marked_read': '所有通知已标记为已读 ✨',
      'clear_notifs_title': '清空通知？',
      'clear_notifs_confirm': '您确定要清除所有通知记录吗？',
      'time_now': '刚刚',
      'time_yesterday': '昨天',
      'time_ago_m': '{n}分钟前',
      'time_ago_h': '{n}小时前',
      'time_ago_d': '{n}天前',
      'notif_all_caught_up': '已处理全部通知！✨',
      'notif_empty_desc': '暂无新通知。\n当有人喜欢你、发送消息或表达心意时，会显示在此处。',
      'notif_title_match': '🎉 配对成功！',
      'notif_body_match': '你和 {name} 互相喜欢！立即发送消息吧。',
      'notif_title_message': '💬 来自 {name} 的新消息',
      'notif_body_new_msg': '你收到了来自 {name} 的新消息',
      'notif_title_interest': '👀 收到新的心动！',
      'notif_body_attention': '{name} 正在吸引你的注意... 💖',
      'notif_body_viewed_profile': '来自 {loc} 的 {name} 正在浏览你的资料！👀✨',
      'notif_body_secret_like': '在 {loc} 有位特别的人悄悄喜欢了你... 🔥',
      'notif_body_spark_interest': '{name} 给你发送了心动信号！立即回复 💌',
      'notif_body_irresistible': '看来 {name} 觉得你的个人资料极具吸引力！😉',
      'notif_title_visit': '👀 有人查看了你的个人资料！',
      'notif_body_profile_peek': '{name} 刚刚查看了你的资料。去打个招呼吧！👋✨',
      'notif_title_like': '💖 有人喜欢了你的个人资料！',
      'notif_body_someone_liked': '{name} 喜欢了你的个人资料！点击查看详情 🔥',
      'notif_title_affinity': '🔥 发现高度契合的对象！',
      'notif_body_high_affinity': '在 {loc} 有位与你契合度高达 {affinity}% 的用户！立即配对！',
      'notif_title_city_profiles': '📍 {loc} 地区新加入的用户',
      'notif_body_new_profiles': '{loc} 新增了 {count} 位新朋友！快来看看吧 ✨',
      'notif_title_cultural': '🎵 发现文化共鸣！',
      'notif_body_cultural_vibe': '你和 {name} 对 {interest} 拥有共同的热情！契合度达 94%。',
      'notif_body_cultural_goal': '我们在 {loc} 发现了一位同样寻找真挚伴侣的用户... 快来看看吧！',
      'notif_body_cultural_interest': '{name} 热爱 {interest} 并且刚刚查看了你的资料... 去打个招呼吧！👋',
      'notif_body_cultural_authentic': '真实契合：你和 {name} 拥有极其相似的兴趣与人生愿景！',
      'notif_title_curiosity': '👀 有人正在关注你...',
      'notif_body_curiosity_30s': '有人在你的照片上停留了超过30秒... 快来看看是谁！',
      'notif_body_vip_like': '你收到了一个 VIP 点赞！在 {loc} 的某人将你置顶推荐。',
      'notif_body_chemistry_98': '98% 默契度！算法为你匹配了本周最合拍的对象。',
      'notif_body_charm_hint': '来自 {loc} 的 {name} 向你投递了心意暗示... 快在失效前打开！',
      'notif_title_antivacuo': '💬 保持互动，让话题继续！',
      'notif_body_chat_spark': '和 {name} 的聊天需要一点火花！问问TA最近的旅行经历吧？✈️',
      'notif_body_chat_momentum': '趁热打铁！{name} 回复了你且当前在线。',
      'notif_body_chat_24h': '配对成功！你有 24 小时时间发送第一条消息。',
      'notif_body_chat_question': '{name} 在聊天中问了你一个问题... 快去回复吧！💌',
      'notif_title_radar': '📍 {loc} 附近雷达动态',
      'notif_body_radar_buzz': '{loc} 今日十分活跃！你附近有超过 120 位活跃单身用户。🔥',
      'notif_body_radar_afternoon': '傍晚的美好时光：谁会与你共饮一杯日落咖啡？☕🌅',
      'notif_body_radar_passport': '全球漫游：来自里斯本和罗安达的用户正在 {loc} 寻找交流与结识！',
      'notif_body_radar_weekend': '周末特刊：一段难忘的精彩对话此刻就能开启。✨',
      'notif_title_daily_bonus': '✨ 每日专属奖励',
      'notif_body_swipes_refreshed': '每日 5 次划卡机会已刷新！快来看看今天的新朋友。',
      'notif_body_profile_trending': '你的个人主页热度飙升！位列本周同城浏览量前列。',
      'notif_title_photo_tip': '📸 获得 3 倍更多点赞！',
      'notif_body_photo_tip': '魅力秘诀：增添一张生活照可让配对成功率提升 3 倍！立即试试。',
      'notif_body_photo_update': '更新个人头像，在同城中脱颖而出！',
      'notif_body_radar_gift': '今日赠礼：你的个人资料已推送到 10 位新用户的专属雷达中！',
      'notif_title_retention': '🔥 今日心动发现',
      'notif_body_retention_nearby': '在 {loc} 发现 5 位全新真实用户！🔥',
      'notif_body_retention_waiting': '精彩不容错过！今天有新的好友正在等待与你相遇 ✨',
      'notif_body_retention_serious': '在 {loc} 附近有人正在寻找真挚走心的交流 💖',
      'notif_body_retention_visitors': '今天有新访客浏览了你的主页！点击查看 👀',
      'notif_title_pro_activated': '👑 VIP 会员已激活！',
      'notif_body_pro_activated': '你的 VIP 会员权益已生效。尽情享受无限喜欢与全球漫游功能！',


      'app_name': 'SparkMatch',


      'tagline': '让真诚的心动创造真实的连结 🌍✨',


      'get_started': '立即开启 🚀',


      'already_have_account': '已有账号 • 立即登录 🔑',


      'sign_in': '登录',


      'sign_up': '注册',


      'create_account': '创建您的账号',


      'welcome_back': '欢迎回来',


      'email_address': '电子邮箱',


      'password': '密码',


      'phone_number': '手机号码',


      'enter_phone': '请输入有效的手机号码。',


      'send_code': '发送短信验证码',


      'verify_code': '验证验证码',


      'no_account_yet': '还没有账号？',


      'choose_country': '选择您的国家 / 地区 📍',


      'choose_country_sub': '选择您当前所在的位置，发现附近或全球范围内的理想伙伴。',


      'search_country': '搜索国家...',


      'select_city': '选择城市 / 区域 🏙️',


      'choose_language': '选择界面语言 🌐',


      'choose_language_sub': '选择您在 SparkMatch 中偏好的使用语言。',


      'gender_title': '向我们介绍一下自己 👤',


      'i_am_a': '我是...',


      'looking_for': '正在寻找...',


      'man': '男士 👨',


      'woman': '女士 👩',


      'non_binary': '非二元性别 / 其他 🌈',


      'looking_men': '男士 👨',


      'looking_women': '女士 👩',


      'looking_everyone': '所有人 👥',


      'continue_btn': '继续 ➡️',


      'back_btn': '返回',


      'cancel': '取消',


      'confirm': '确认',


      'account_setup': '账号与安全 🔐',


      'profile_details': '个人资料详情 ✨',


      'first_name': '名字',


      'age_label': '年龄 (18+)',


      'years_old': '岁',


      'age_required_error': '加入 SparkMatch 必须年满 18 周岁。',


      'filters_title': '探索筛选器 🔍',


      'global_mode': '全球模式（发现全球伙伴）🌍',


      'global_mode_sub': '探索来自世界各地的单身伙伴',


      'age_range': '年龄范围',


      'distance': '最大距离',


      'relationship_goals': '交友目标',


      'interests_hobbies': '兴趣与爱好',


      'verified_only': '仅限已认证资料 ✨',


      'verified_only_sub': '仅显示带有认证徽章的会员',


      'online_now': '当前在线 🟢',


      'online_now_sub': '显示当前活跃的会员',


      'apply_filters': '应用筛选 🚀',


      'reset_filters': '重置全部',


      'settings_title': '设置与偏好 ⚙️',


      'pro_active': 'SparkMatch Pro 已激活 👑',


      'pro_free': '免费 SparkMatch 账号',


      'pro_perks_subtitle': '无限滑动与全球通行证',


      'free_swipes_left': '今日剩余 5 次免费滑动',


      'manage': '管理',


      'upgrade_pro': '升级 Pro',


      'language_region': '语言与地区 🌍',


      'looking_for_title': '交友期望（想认识的人）👥',


      'women': '女士 👩',


      'men': '男士 👨',


      'everyone': '所有人 👥',


      'search_radius': '搜索半径',


      'age_range_preferred': '期望年龄范围',


      'push_notifications': '消息推送',


      'notification_center': '通知中心',


      'notification_center_sub': '查看点赞、配对和消息记录',


      'new_matches': '新配对通知',


      'new_matches_sub': '当有人点赞或配对时通知',


      'new_messages': '新私信通知',


      'new_messages_sub': '当收到新聊天消息时通知',


      'account_management': '账号管理',


      'pause_account': '暂停账号',


      'pause_account_sub': '在发现页面中暂时隐藏您的个人资料',


      'logout': '退出登录',


      'delete_account': '永久注销账号',


      'delete_account_confirm': '您确定要永久注销该账号吗？此操作无法撤销。',


      'admin_panel': '管理员控制台 👑',


      'admin_manual_pro': '手动开通 Pro 权限 (Admin)',


      'chat': '聊天',


      'messages': '消息',


      'notifications': '通知',


      'profile': '个人资料',


      'discovery': '探索发现',


      'likes_you': '喜欢你的人',


      'choose_on_map': '在地图上选择 🗺️',


      'refresh_discovery': '刷新发现 🔄',


      'no_profiles_found': '未找到符合条件的个人资料 🌍',


      'try_global_mode': '尝试切换至全球模式或调整筛选条件。\\n邀请好友加入 SparkMatch！🚀✨',


      'view_profile': '查看资料',


      'cat_recommended': '🌟 推荐伙伴',


      'cat_goals': '🎯 相同目标',


      'cat_interests': '✨ 相似兴趣',


      'cat_community': '🌍 同一社区',


      'start_chat': '发起聊天',


      'searching_profiles': '正在为您寻找心动伙伴...',


      'super_admin_banner': '超级管理员账号已激活 👑 • 终身享有 Pro 特权',


      'pro_active_banner': 'SparkMatch Pro 已激活 ⭐ • 无限滑动与全球通行证',


      'trial_mode_banner': '免费试用期 ({days}天) ⏳ • 畅享 SparkMatch 全部功能',


      'free_mode_banner': '免费账号 • 升级至 SparkMatch Pro 解锁无限滑动',


      'keys_legend': '快捷键: ⬅️ 跳过  •  ⬆️ 超级喜欢  •  ➡️ 喜欢  •  空格 撤销',


      'back_to_discovery': '返回发现页面',


      'matches_and_chats': '心动配对与聊天',


      'no_matches_yet': '暂无新配对',


      'explore_profiles': '探索心动伙伴',


      'explore_profiles_sub': '继续探索发现世界各地真挚的美好连结！🌍✨',


      'active_chats': '活跃聊天',


      'no_chats_yet': '暂无聊天记录',


      'no_chats_sub': '当您与他人成功配对后，聊天消息将显示在这里！',


      'my_profile': '我的资料',


      'edit_profile': '编辑资料',


      'save_profile': '保存资料',


      'save_changes': '保存资料修改',


      'my_bio': '个人简介',


      'about_me': '关于我',


      'not_for_me': '暂不考虑',


      'dealbreakers': '不可接受 🚫',


      'profile_photos': '个人相册',


      'upload_photo': '上传照片',


      'photo_main': '⭐ 主封面',


      'photo_added_success': '新照片已成功添加并保存！🎉',


      'profile_saved_success': '个人资料已成功更新保存！💾✨',


      'name_empty_error': '名字不能为空。',


      'type_message': '输入聊天消息...',


      'offline': '离线',


      'online': '在线',


      'chat_started': '已发起对话',


      'verified_member': '已认证会员 ✨',


      'super_admin': '超级管理员 👑',


      'its_a_match': '配对成功！🎉',


      'send_spark_msg': '发送心动私信 💬',


      'keep_swiping': '继续探索',


      'gesture_guide': '手势指引',


      'step': '步骤',


      'swipe_right_title': '向右滑动',


      'swipe_right_desc': '心动了吗？向右滑动送出喜欢。如果对方也喜欢你，即刻配对成功！❤️',


      'tutorial_badge_like': '喜欢 ➡️',


      'swipe_left_title': '向左滑动',


      'swipe_left_desc': '不是你的类型？向左滑动轻松跳过并浏览下一位。✖️',


      'tutorial_badge_pass': '⬅️ 跳过',


      'swipe_up_title': '向上滑动',


      'swipe_up_desc': '想了解更多？向上滑动或点击查看完整资料，浏览所有照片、简介与生活方式！📜',


      'tutorial_badge_view_profile': '⬆️ 查看完整资料',


      'chat_connect_title': '即时畅聊与互动 💬',


      'chat_connect_desc': '不想等待配对？点击聊天按钮即可立即发送私信畅聊！',


      'tutorial_badge_direct_chat': '直接聊天 💬',


      'skip_btn': '跳过',


      'next_btn': '下一步 ➡️',


      'got_it_btn': '明白！立即开始配对 🚀',


      'total_users': '总用户数',


      'verified_accounts': '已认证账号',


      'pro_subscribers': 'Pro 尊贵会员 👑',


      'search_users_placeholder': '按姓名、邮箱、城市或国家搜索...',


      'admin_restricted_title': '超级管理员专区 🛡️',


      'admin_restricted_desc': '该区域仅限系统超级管理员访问。请使用授权的超级管理员账号登录。',


      'go_to_login': '前往超级管理员登录',


      'welcome_admin': '欢迎回来',


      'platform_admin_desc': 'SparkMatch 平台超级管理员',


      'start_support_chat': '发起客服/账号支持对话 💬',


      'downgrade_free': '降级为免费账号 🔻',


      'grant_badge': '授予认证徽章 ⭐',


      'remove_badge': '收回认证徽章 ⭐',


      'delete_user_confirm': '您确定要从数据库中永久删除该用户吗？',


      'delete_permanent': '永久删除 🗑️',


      'confirm_action': '确认操作',


      'deleting_account_progress': '正在永久注销账号并清除数据...',


      'account_deleted_success': '您的账号与数据已成功注销清除。',


      'photos_title': '照片相册',


      'logout_title': '退出登录',


      'notif_body_cultural': '探索与您有着相同文化背景与兴趣的单身伙伴。',


      'notif_title_tip': '✨ 每日心动贴士！',


      'notif_body_tip': '上传高质量生活美照，可让配对成功率提升 3 倍！',


        },
  };

  String get(String key) {
    return _localizedValues[languageCode]?[key] ??
        _localizedValues['en']?[key] ??
        key;
  }

  // --- Profile Intentions Localization ---
  static final Map<String, Map<String, String>> _intentionsMap = {
    'relacionamento_serio': {
      'en': 'Long-Term Relationship 💍',


      'pt': 'Relacionamento Sério 💍',


      'fr': 'Relation Sérieuse & Durable 💍',


      'es': 'Relación Estable & Seria 💍',


      'zu': 'Ubudlelwano Besikhathi Eside 💍',


      'xh': 'Ubudlelwane Bexesha Elide 💍',


      'af': 'Langtermyn Verhouding 💍',


      'sn': 'Hukama Hwakadzama 💍',


      'sw': 'Uhusiano wa Muda Mrefu 💍',


      'zh': '认真长久恋爱 💍',


    },
    'algo_casual': {
      'en': 'Casual Dating ✨',


      'pt': 'Algo Casual ✨',


      'fr': 'Rencontres Informelles ✨',


      'es': 'Algo Informal & Divertido ✨',


      'zu': 'Okungajwayelekile ✨',


      'xh': 'Into Engaqhelekanga ✨',


      'af': 'Iets Informeel ✨',


      'sn': 'Zvekungonakidzwa ✨',


      'sw': 'Uhusiano wa Kawaida ✨',


      'zh': '轻松随意约会 ✨',


    },
    'fazer_amigos': {
      'en': 'New Friends & Coffee ☕',


      'pt': 'Fazer Novos Amigos ☕',


      'fr': 'Se Faire de Nouveaux Amis ☕',


      'es': 'Hacer Nuevos Amigos ☕',


      'zu': 'Ukwenza Abangane Abasha ☕',


      'xh': 'Ukwenza Abahlobo Abatsha ☕',


      'af': 'Maak Nuwe Vriende ☕',


      'sn': 'Kuwana Shamwari Idzva ☕',


      'sw': 'Kupata Marafiki Wapya ☕',


      'zh': '结识新朋友与喝咖啡 ☕',


    },
    'descobrir_calma': {
      'en': 'Open to Possibilities 🌊',


      'pt': 'Descobrir com Calma 🌊',


      'fr': 'Prendre le Temps & Découvrir 🌊',


      'es': 'Abierto a Posibilidades 🌊',


      'zu': 'Vulelekile Emathubeni 🌊',


      'xh': 'Vulelekile Kumathuba 🌊',


      'af': 'Oop vir Moontlikhede 🌊',


      'sn': 'Kuona Zvinoitika 🌊',


      'sw': 'Funguka kwa Fursa 🌊',


      'zh': '顺其自然探索 🌊',


    },
    'conversar_conectar': {
      'en': 'Chat & Connect 🗣️',


      'pt': 'Conversar & Conectar 🗣️',


      'fr': 'Discuter & Connecter 🗣️',


      'es': 'Charlar & Conectar 🗣️',


      'zu': 'Xoxa & Xhuma 🗣️',


      'xh': 'Ncokola & Qhagamshela 🗣️',


      'af': 'Klets & Konnekteer 🗣️',


      'sn': 'Kutaura & Kubatana 🗣️',


      'sw': 'Zungumza & Ungana 🗣️',


      'zh': '畅聊与交流 🗣️',


    },
    'parceiro_vida': {
      'en': 'Life Partner 🤝',


      'pt': 'Parceiro de Vida 🤝',


      'fr': 'Partenaire de Vie 🤝',


      'es': 'Compañero de Vida 🤝',


      'zu': 'Umlingani Wempilo 🤝',


      'xh': 'Iqabane Lobomi 🤝',


      'af': 'Lewensmaat 🤝',


      'sn': 'Wokurarama Naye 🤝',


      'sw': 'Mwenzi wa Maisha 🤝',


      'zh': '终生伴侣 🤝',


    },
  };

  String localizeIntention(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    final clean = raw.toLowerCase().trim();

    String? key;
    if (clean.contains('sério') || clean.contains('serio') || clean.contains('long-term') || clean.contains('long term') || clean.contains('sérieuse') || clean.contains('seria') || clean.contains('eside') || clean.contains('elide') || clean.contains('langtermyn') || clean.contains('hwakadzama') || clean.contains('mrefu') || clean.contains('长久')) {
      key = 'relacionamento_serio';
    } else if (clean.contains('casual') || clean.contains('informel') || clean.contains('informal') || clean.contains('zvekungonakidzwa') || clean.contains('kawaida') || clean.contains('随意')) {
      key = 'algo_casual';
    } else if (clean.contains('amigo') || clean.contains('friend') || clean.contains('coffee') || clean.contains('amis') || clean.contains('abangane') || clean.contains('abahlobo') || clean.contains('vriende') || clean.contains('shamwari') || clean.contains('marafiki') || clean.contains('朋友')) {
      key = 'fazer_amigos';
    } else if (clean.contains('calma') || clean.contains('possibilit') || clean.contains('descobrir') || clean.contains('figure out') || clean.contains('temps') || clean.contains('emathubeni') || clean.contains('kumathuba') || clean.contains('moontlikhede') || clean.contains('zvinoitika') || clean.contains('fursa') || clean.contains('顺其自然')) {
      key = 'descobrir_calma';
    } else if (clean.contains('conversar') || clean.contains('chat') || clean.contains('conectar') || clean.contains('connect') || clean.contains('discuter') || clean.contains('charlar') || clean.contains('xoxa') || clean.contains('ncokola') || clean.contains('klets') || clean.contains('kutaura') || clean.contains('zungumza') || clean.contains('畅聊')) {
      key = 'conversar_conectar';
    } else if (clean.contains('vida') || clean.contains('partner') || clean.contains('parceiro') || clean.contains('partenaire') || clean.contains('compañero') || clean.contains('wempilo') || clean.contains('lobomi') || clean.contains('lewensmaat') || clean.contains('wokurarama') || clean.contains('maisha') || clean.contains('伴侣')) {
      key = 'parceiro_vida';
    }

    if (key != null && _intentionsMap.containsKey(key)) {
      return _intentionsMap[key]?[languageCode] ?? _intentionsMap[key]?['en'] ?? raw;
    }
    return raw;
  }

  // --- Hobbies, Lifestyle & Dealbreaker Tags Localization ---
  static final Map<String, Map<String, String>> _tagsMap = {
    'semba': {
      'en': 'Semba & Dance 💃',


      'pt': 'Semba 💃',


      'fr': 'Semba & Danse 💃',


      'es': 'Semba & Baile 💃',


      'zu': 'Umdanso weSemba 💃',


      'xh': 'Umdanso weSemba 💃',


      'af': 'Semba & Dans 💃',


      'sn': 'Mutambo weSemba 💃',


      'sw': 'Muziki wa Semba 💃',


      'zh': 'Semba 舞蹈 💃',


    },
    'kizomba': {
      'en': 'Kizomba & Afrobeats 🕺',


      'pt': 'Kizomba 🕺',


      'fr': 'Kizomba & Rythmes 🕺',


      'es': 'Kizomba & Ritmos 🕺',


      'zu': 'I-Kizomba ne-Afrobeats 🕺',


      'xh': 'I-Kizomba ne-Afrobeats 🕺',


      'af': 'Kizomba & Ritmes 🕺',


      'sn': 'Kizomba neAfrobeats 🕺',


      'sw': 'Kizomba & Midundo 🕺',


      'zh': 'Kizomba 舞蹈 🕺',


    },
    'funk': {
      'en': 'Funk & Beats 🎶',


      'pt': 'Funk 🎶',


      'fr': 'Funk & Rythmes 🎶',


      'es': 'Funk & Ritmos 🎶',


      'zu': 'Umculo weFunk 🎶',


      'xh': 'Umculo weFunk 🎶',


      'af': 'Funk-musiek 🎶',


      'sn': 'Mumhanzi weFunk 🎶',


      'sw': 'Muziki wa Funk 🎶',


      'zh': 'Funk 音乐 🎶',


    },
    'fado': {
      'en': 'Acoustic & Fado 🎸',


      'pt': 'Fado 🎸',


      'fr': 'Fado & Guitare 🎸',


      'es': 'Fado & Guitarra 🎸',


      'zu': 'Umculo weFado 🎸',


      'xh': 'Umculo weFado 🎸',


      'af': 'Fado & Kitaar 🎸',


      'sn': 'Mumhanzi weFado 🎸',


      'sw': 'Muziki wa Fado 🎸',


      'zh': '法朵民谣吉他 🎸',


    },
    'churrasco': {
      'en': 'BBQ & Grill 🍖',


      'pt': 'Churrasco 🍖',


      'fr': 'Barbecue & Grillades 🍖',


      'es': 'Barbacoa & Asados 🍖',


      'zu': 'Ukosa Inyama (Braai) 🍖',


      'xh': 'Ukosa Inyama (Braai) 🍖',


      'af': 'Braai & Braaivleis 🍖',


      'sn': 'Kugocha Nyama (Braai) 🍖',


      'sw': 'Nyama Choma 🍖',


      'zh': '户外烧烤与美食 🍖',


    },
    'praia': {
      'en': 'Beach & Sunset 🌅',


      'pt': 'Praia & Pôr do Sol 🌅',


      'fr': 'Plage & Coucher de Soleil 🌅',


      'es': 'Playa & Atardecer 🌅',


      'zu': 'Ibhishi Nokushona Kwelanga 🌅',


      'xh': 'Ulwandle Nokutshona Kwelanga 🌅',


      'af': 'Strand & Sonsondergang 🌅',


      'sn': 'Gungwa neKuvira kweZuva 🌅',


      'sw': 'Pwani & Machweo ya Jua 🌅',


      'zh': '海滩与日落美景 🌅',


    },
    'viagens': {
      'en': 'Travel & Roadtrips ✈️',


      'pt': 'Viagens ✈️',


      'fr': 'Voyages & Découvertes ✈️',


      'es': 'Viajes & Aventuras ✈️',


      'zu': 'Ukuhamba & Ukuvakasha ✈️',


      'xh': 'Uhambo & Ukhenketho ✈️',


      'af': 'Reise & Avonture ✈️',


      'sn': 'Kufamba & Kushanya ✈️',


      'sw': 'Kusafiri & Utalii ✈️',


      'zh': '旅行与探索 ✈️',


    },
    'cafe': {
      'en': 'Coffee Culture ☕',


      'pt': 'Café Forte ☕',


      'fr': 'Café Corsé ☕',


      'es': 'Café Fuerte ☕',


      'zu': 'Ikhofi Eliqinile ☕',


      'xh': 'Ikofu Eqinileyo ☕',


      'af': 'Sterk Koffie ☕',


      'sn': 'Kofi Inopisa ☕',


      'sw': 'Kahawa Kali ☕',


      'zh': '浓香咖啡文化 ☕',


    },
    'futebol': {
      'en': 'Football & Sports ⚽',


      'pt': 'Futebol ⚽',


      'fr': 'Football & Sports ⚽',


      'es': 'Fútbol & Deportes ⚽',


      'zu': 'Ibhola Lezinyawo ⚽',


      'xh': 'Ibhola Ekhatywayo ⚽',


      'af': 'Sokker & Sport ⚽',


      'sn': 'Bhora reMutsoka ⚽',


      'sw': 'Soka & Michezo ⚽',


      'zh': '足球与运动 ⚽',


    },
    'cinema': {
      'en': 'Movies & Popcorn 🍿',


      'pt': 'Cinema & Pipoca 🍿',


      'fr': 'Cinéma & Popcorn 🍿',


      'es': 'Cine & Palomitas 🍿',


      'zu': 'Amabhayisikobho 🍿',


      'xh': 'Iimuvi & Iipopcorn 🍿',


      'af': 'Flieks & Springmielies 🍿',


      'sn': 'Mafirimu & Popcorn 🍿',


      'sw': 'Filamu & Popcorn 🍿',


      'zh': '电影与爆米花 🍿',


    },
    'gaming': {
      'en': 'Gaming & Tech 🎮',


      'pt': 'Gaming 🎮',


      'fr': 'Jeux Vidéo & Geek 🎮',


      'es': 'Videojuegos & Gaming 🎮',


      'zu': 'Imidlalo Ye-Video 🎮',


      'xh': 'Imidlalo Ye-Video 🎮',


      'af': 'Videospeletjies 🎮',


      'sn': 'Mitambo yeVideo 🎮',


      'sw': 'Michezo ya Video 🎮',


      'zh': '电竞游戏与科技 🎮',


    },
    'gastronomia': {
      'en': 'Local Food & Dining 🍲',


      'pt': 'Gastronomia Local 🍲',


      'fr': 'Gastronomie Locale 🍲',


      'es': 'Gastronomía Local 🍲',


      'zu': 'Ukudla Kwasekhaya 🍲',


      'xh': 'Ukutya Kwasekuhlaleni 🍲',


      'af': 'Plaaslike Kos & Restaurante 🍲',


      'sn': 'Zvekudya zveMunharaunda 🍲',


      'sw': 'Vyakula vya Asili 🍲',


      'zh': '地方特色美食 🍲',


    },
    'writing': {
      'en': 'Writing & Books 📝',


      'pt': 'Escrita & Leitura 📝',


      'fr': 'Écriture & Lecture 📝',


      'es': 'Escritura & Libros 📝',


      'zu': 'Ukubhala & Izincwadi 📝',


      'xh': 'Ukubhala & Iincwadi 📝',


      'af': 'Skryf & Boeke 📝',


      'sn': 'Kunyora & Mabhuku 📝',


      'sw': 'Uandishi & Vitabu 📝',


      'zh': '写作与阅读 📝',


    },
    'dancing': {
      'en': 'Dancing 💃',


      'pt': 'Dança 💃',


      'fr': 'Danse 💃',


      'es': 'Baile 💃',


      'zu': 'Umdanso 💃',


      'xh': 'Umxhentso 💃',


      'af': 'Dans 💃',


      'sn': 'Kutamba 💃',


      'sw': 'Kucheza Ngoma 💃',


      'zh': '舞蹈 💃',


    },
    'rnb': {
      'en': 'R&B & Soul 🎵',


      'pt': 'R&B & Soul 🎵',


      'fr': 'R&B & Soul 🎵',


      'es': 'R&B & Soul 🎵',


      'zu': 'I-R&B ne-Soul 🎵',


      'xh': 'I-R&B ne-Soul 🎵',


      'af': 'R&B & Soul 🎵',


      'sn': 'R&B neSoul 🎵',


      'sw': 'R&B & Soul 🎵',


      'zh': '节奏蓝调与灵魂乐 🎵',


    },
    'marrabenta': {
      'en': 'Marrabenta & Live Music 🎶',


      'pt': 'Marrabenta 🎶',


      'fr': 'Marrabenta & Musique Live 🎶',


      'es': 'Marrabenta & Música en Vivo 🎶',


      'zu': 'Umculo weMarrabenta 🎶',


      'xh': 'Umculo weMarrabenta 🎶',


      'af': 'Marrabenta & Lewendige Musiek 🎶',


      'sn': 'Mumhanzi weMarrabenta 🎶',


      'sw': 'Muziki wa Marrabenta 🎶',


      'zh': 'Marrabenta 现场音乐 🎶',


    },
    // Dealbreakers
    'pontualidade': {
      'en': 'Being Late / Unpunctual ⏰',


      'pt': 'Falta de Pontualidade ⏰',


      'fr': 'Retards / Manque de Ponctualité ⏰',


      'es': 'Impuntualidad ⏰',


      'zu': 'Ukungagcini Isikhathi ⏰',


      'xh': 'Ukungafiki Ngexesha ⏰',


      'af': 'Laatkom & Onpunktueel ⏰',


      'sn': 'Kusanonoka ⏰',


      'sw': 'Kuchelewa Miadi ⏰',


      'zh': '迟到不守时 ⏰',


    },
    'superficialidade': {
      'en': 'Superficiality 🙄',


      'pt': 'Superficialidade 🙄',


      'fr': 'Superficialité 🙄',


      'es': 'Superficialidad 🙄',


      'zu': 'Ukuzenzisa 🙄',


      'xh': 'Ubukhohlisi 🙄',


      'af': 'Oppervlakkigheid 🙄',


      'sn': 'Kusaziva 🙄',


      'sw': 'Tabia ya Juu Juu 🙄',


      'zh': '肤浅虚假 🙄',


    },
    'preconceito': {
      'en': 'Prejudice & Bigotry 🚫',


      'pt': 'Preconceito 🚫',


      'fr': 'Préjugés & Intolérance 🚫',


      'es': 'Prejuicios & Intolerancia 🚫',


      'zu': 'Ubandlululo 🚫',


      'xh': 'Ucalucalulo 🚫',


      'af': 'Vooroordeel 🚫',


      'sn': 'Rusaruraganda 🚫',


      'sw': 'Ubaguzi 🚫',


      'zh': '偏见与歧视 🚫',


    },
    'cigarro': {
      'en': 'Smoking / Vaping 🚬',


      'pt': 'Vape / Cigarro 🚬',


      'fr': 'Cigarette / Vape 🚬',


      'es': 'Fumar / Vapear 🚬',


      'zu': 'Ukubhema / Vape 🚬',


      'xh': 'Ukutshaya / Vape 🚬',


      'af': 'Rook / Vape 🚬',


      'sn': 'Kuputa Fodya 🚬',


      'sw': 'Kuvuta Sigara / Vape 🚬',


      'zh': '抽烟或电子烟 🚬',


    },
    'humor': {
      'en': 'No Sense of Humor 😶',


      'pt': 'Falta de Sentido de Humor 😶',


      'fr': "Manque d'Humour 😶",
      'es': 'Falta de Sentido del Humor 😶',


      'zu': 'Ukungabi Namancoko 😶',


      'xh': 'Ukungabi Nahlekisa 😶',


      'af': 'Geen Gevoel vir Humor 😶',


      'sn': 'Kushaya Majee 😶',


      'sw': 'Kukosa Ucheshi 😶',


      'zh': '缺乏幽默感 😶',


    },
    'uma_palavra': {
      'en': 'One-Word Replies 📱',


      'pt': 'Mensagens de Uma Palavra 📱',


      'fr': "Réponses d'un Seul Mot 📱",
      'es': 'Respuestas de Una Palabra 📱',


      'zu': 'Imiyalezo Yegama Elilodwa 📱',


      'xh': 'Imiyalezo Yegama Elinye 📱',


      'af': 'Een-Woord Boodskappe 📱',


      'sn': 'Mhinduro dzeIzwi Rimwe 📱',


      'sw': 'Meseji za Neno Moja 📱',


      'zh': '只回单个字 📱',


    },
    'empatia': {
      'en': 'Lack of Empathy 💔',


      'pt': 'Falta de Empatia 💔',


      'fr': "Manque d'Empathie 💔",
      'es': 'Falta de Empatía 💔',


      'zu': 'Ukungabi Nozwelo 💔',


      'xh': 'Ukungabi Novelwano 💔',


      'af': 'Gebrek aan Empatie 💔',


      'sn': 'Kushaya Tsitsi 💔',


      'sw': 'Ukosefu wa Huruma 💔',


      'zh': '缺乏同理心 💔',


    },
    'drama': {
      'en': 'Unnecessary Drama 🎭',


      'pt': 'Drama Desnecessário 🎭',


      'fr': 'Drames Inutiles 🎭',


      'es': 'Dramas Innecesarios 🎭',


      'zu': 'Umsindo Ongenasidingo 🎭',


      'xh': 'Ingxabano Engenasidingo 🎭',


      'af': 'Onnodige Drama 🎭',


      'sn': 'Nyaya Dzisina Maturo 🎭',


      'sw': 'Mizozo Isiyo na Lazima 🎭',


      'zh': '无意义抓马戏剧化 🎭',


    },
    // Desired Qualities & Basics
    'confidence': {
      'en': 'Confidence',


      'pt': 'Autoconfiança',


      'fr': 'Confiance en soi',


      'es': 'Autoconfianza',


      'zu': 'Ukuzethemba',


      'xh': 'Ukuzithemba',


      'af': 'Selfvertroue',


      'sn': 'Kuzvivimba',


      'sw': 'Kujiamini',


      'zh': '自信',


    },
    'kindness': {
      'en': 'Kindness',


      'pt': 'Gentileza',


      'fr': 'Bienveillance',


      'es': 'Amabilidad & Bondad',


      'zu': 'Umusa',


      'xh': 'Ububele',


      'af': 'Vriendelikheid',


      'sn': 'Moyo Munyoro',


      'sw': 'Wema & Ukarimu',


      'zh': '善良友爱',


    },
    'emotional_intelligence': {
      'en': 'Emotional Intelligence',


      'pt': 'Inteligência Emocional',


      'fr': 'Intelligence Émotionnelle',


      'es': 'Inteligencia Emocional',


      'zu': 'Ukuhlakanipha Kwezemizwa',


      'xh': 'Ubulumko Beemvakalelo',


      'af': 'Emosionele Intelligensie',


      'sn': 'Kungwara kwePfungwa',


      'sw': 'Uelewa wa Kihisia',


      'zh': '情商高',


    },
    'sincerity': {
      'en': 'Honesty & Sincerity',


      'pt': 'Sinceridade',


      'fr': 'Sincérité & Honnêteté',


      'es': 'Sinceridad & Honestidad',


      'zu': 'Ubuqotho',


      'xh': 'Unyaniselo',


      'af': 'Eerlikheid & Opregtheid',


      'sn': 'Kutendeseka',


      'sw': 'Ukweli na Uaminifu',


      'zh': '真诚坦率',


    },
    'sense_of_humor': {
      'en': 'Sense of Humor',


      'pt': 'Sentido de Humor',


      'fr': "Sens de l'Humour",
      'es': 'Sentido del Humor',


      'zu': 'Amancoko',


      'xh': 'Ukuhleka',


      'af': 'Gevoel vir Humor',


      'sn': 'Majee Akanaka',


      'sw': 'Ucheshi',


      'zh': '幽默感',


    },
    'graduate_degree': {
      'en': 'Graduate Degree 🎓',


      'pt': 'Licenciatura / Superior 🎓',


      'fr': 'Diplôme Universitaire 🎓',


      'es': 'Título Universitario 🎓',


      'zu': 'Iziqu Zasenyuvesi 🎓',


      'xh': 'Isidanga Senyuvesi 🎓',


      'af': 'Universiteitsgraad 🎓',


      'sn': 'Dhigirii yeYunivhesiti 🎓',


      'sw': 'Shahada ya Chuo Kikuu 🎓',


      'zh': '大学本科及以上 🎓',


    },
    'drinking_no': {
      'en': 'Non-drinker 🚫',


      'pt': 'Não bebo 🚫',


      'fr': "Ne boit pas d'alcool 🚫",
      'es': 'No bebo alcohol 🚫',


      'zu': 'Angiphuzi 🚫',


      'xh': 'Andiseli 🚫',


      'af': 'Nie-drinker 🚫',


      'sn': 'Handinwe 🚫',


      'sw': 'Sinywi Pombe 🚫',


      'zh': '不饮酒 🚫',


    },
    'drinking_socially': {
      'en': 'Socially 🍷',


      'pt': 'Socialmente 🍷',


      'fr': 'Socialement 🍷',


      'es': 'Socialmente 🍷',


      'zu': 'Ngokwenhlalo 🍷',


      'xh': 'Ngokwentlalo 🍷',


      'af': 'Sosiaal 🍷',


      'sn': 'NeShamwari 🍷',


      'sw': 'Kijamii 🍷',


      'zh': '社交聚会浅酌 🍷',


    },
    'smoking_no': {
      'en': 'Non-smoker 🚭',


      'pt': 'Não fumo 🚭',


      'fr': 'Non-fumeur 🚭',


      'es': 'No fumador 🚭',


      'zu': 'Angibhemi 🚭',


      'xh': 'Anditshayi 🚭',


      'af': 'Nie-roker 🚭',


      'sn': 'Handiputi 🚭',


      'sw': 'Sivuti Sigara 🚭',


      'zh': '不吸烟 🚭',


    },
    'want_kids': {
      'en': 'Want kids 👶',


      'pt': 'Quero ter filhos 👶',


      'fr': 'Veut des enfants 👶',


      'es': 'Quiero tener hijos 👶',


      'zu': 'Ngifuna izingane 👶',


      'xh': 'Ndifuna abantwana 👶',


      'af': 'Wil kinders hê 👶',


      'sn': 'Ndinoda vana 👶',


      'sw': 'Ninataka watoto 👶',


      'zh': '想要孩子 👶',


    },
    'no_kids': {
      'en': "Don't have kids 🍼",
      'pt': 'Não tenho filhos 🍼',


      'fr': "N'a pas d'enfants 🍼",
      'es': 'No tengo hijos 🍼',


      'zu': 'Anginazo izingane 🍼',


      'xh': 'Andinabantwana 🍼',


      'af': 'Het nie kinders nie 🍼',


      'sn': 'Handina vana 🍼',


      'sw': 'Sina watoto 🍼',


      'zh': '暂无子女 🍼',


    },
    'moderate': {
      'en': 'Moderate 🏛️',


      'pt': 'Moderado 🏛️',


      'fr': 'Modéré 🏛️',


      'es': 'Moderado 🏛️',


      'zu': 'Okumaphakathi 🏛️',


      'xh': 'Okuphakathi 🏛️',


      'af': 'Gematig 🏛️',


      'sn': 'Pakati nepakati 🏛️',


      'sw': 'Msimamo wa Kati 🏛️',


      'zh': '温和派 🏛️',


    },
    'christian': {
      'en': 'Christian ⛪',


      'pt': 'Cristão ⛪',


      'fr': 'Chrétien ⛪',


      'es': 'Cristiano ⛪',


      'zu': 'Umkrestu ⛪',


      'xh': 'Umkristu ⛪',


      'af': 'Christen ⛪',


      'sn': 'MuKristu ⛪',


      'sw': 'Mkristo ⛪',


      'zh': '基督教 ⛪',


    },
    'spiritual': {
      'en': 'Spiritual 😌',


      'pt': 'Espiritual 😌',


      'fr': 'Spirituel 😌',


      'es': 'Espiritual 😌',


      'zu': 'Kwezomoya 😌',


      'xh': 'Kwezomoya 😌',


      'af': 'Spiriteel 😌',


      'sn': 'KweMweya 😌',


      'sw': 'Kiroho 😌',


      'zh': '崇尚心灵精神 😌',


    },
  };

  String localizeTag(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    final clean = raw.toLowerCase().trim();

    String? key;
    if (clean.contains('semba')) key = 'semba';
    else if (clean.contains('kizomba')) key = 'kizomba';
    else if (clean.contains('funk')) key = 'funk';
    else if (clean.contains('fado')) key = 'fado';
    else if (clean.contains('churrasco') || clean.contains('bbq') || clean.contains('grill') || clean.contains('braai') || clean.contains('asado')) key = 'churrasco';
    else if (clean.contains('praia') || clean.contains('beach') || clean.contains('sunset') || clean.contains('pôr do sol') || clean.contains('plage') || clean.contains('playa') || clean.contains('ibhishi') || clean.contains('ulwandle') || clean.contains('strand') || clean.contains('pwani') || clean.contains('海滩')) key = 'praia';
    else if (clean.contains('viagen') || clean.contains('travel') || clean.contains('viagem') || clean.contains('voyage') || clean.contains('viaje') || clean.contains('reise') || clean.contains('kusafiri') || clean.contains('旅行')) key = 'viagens';
    else if (clean.contains('café') || clean.contains('cafe') || clean.contains('coffee') || clean.contains('ikofu') || clean.contains('koffie') || clean.contains('kahawa') || clean.contains('咖啡')) key = 'cafe';
    else if (clean.contains('futebol') || clean.contains('football') || clean.contains('soccer') || clean.contains('fútbol') || clean.contains('sokker') || clean.contains('soka') || clean.contains('足球')) key = 'futebol';
    else if (clean.contains('cinema') || clean.contains('pipoca') || clean.contains('movie') || clean.contains('popcorn') || clean.contains('cinéma') || clean.contains('cine') || clean.contains('flieks') || clean.contains('filamu') || clean.contains('电影')) key = 'cinema';
    else if (clean.contains('gaming') || clean.contains('jogo') || clean.contains('games') || clean.contains('jeux') || clean.contains('videojuego') || clean.contains('speletjie') || clean.contains('michezo') || clean.contains('游戏')) key = 'gaming';
    else if (clean.contains('gastronomia') || clean.contains('food') || clean.contains('dining') || clean.contains('gastronomie') || clean.contains('gastronomía') || clean.contains('ukudla') || clean.contains('kos') || clean.contains('vyakula') || clean.contains('美食')) key = 'gastronomia';
    else if (clean.contains('writing') || clean.contains('escrita') || clean.contains('écriture') || clean.contains('escritura') || clean.contains('ukubhala') || clean.contains('skryf') || clean.contains('uandishi') || clean.contains('写作')) key = 'writing';
    else if (clean.contains('dancing') || clean.contains('dança') || clean.contains('danse') || clean.contains('baile') || clean.contains('umdanso') || clean.contains('dans') || clean.contains('kucheza') || clean.contains('舞蹈')) key = 'dancing';
    else if (clean.contains('r&b') || clean.contains('rnb')) key = 'rnb';
    else if (clean.contains('marrabenta')) key = 'marrabenta';
    else if (clean.contains('pontualidade') || clean.contains('punctual') || clean.contains('late') || clean.contains('retard') || clean.contains('impuntual') || clean.contains('isikhathi') || clean.contains('laatkom') || clean.contains('kuchelewa') || clean.contains('迟到')) key = 'pontualidade';
    else if (clean.contains('superficial') || clean.contains('ukuzenzisa') || clean.contains('oppervlakkig') || clean.contains('肤浅')) key = 'superficialidade';
    else if (clean.contains('preconceito') || clean.contains('prejudice') || clean.contains('préjugé') || clean.contains('prejuicio') || clean.contains('ubandlululo') || clean.contains('vooroordeel') || clean.contains('ubaguzi') || clean.contains('偏见')) key = 'preconceito';
    else if (clean.contains('cigarro') || clean.contains('vape') || clean.contains('smok') || clean.contains('fumeur') || clean.contains('fumador') || clean.contains('fuma') || clean.contains('fumo') || clean.contains('bhema') || clean.contains('tshaya') || clean.contains('rook') || clean.contains('kuputa') || clean.contains('kuvuta') || clean.contains('烟')) {
      if (clean == 'no' || clean == 'não' || clean == 'não 🚬' || clean.contains('non') || clean.contains('nie') || clean.contains('handiputi') || clean.contains('sivuti') || clean.contains('不')) key = 'smoking_no';
      else key = 'cigarro';
    }
    else if (clean.contains('humor') || clean.contains('amancoko') || clean.contains('ucheshi') || clean.contains('幽默')) key = 'humor';
    else if (clean.contains('palavra') || clean.contains('one-word') || clean.contains('mot') || clean.contains('palabra') || clean.contains('elilodwa') || clean.contains('boodskappe') || clean.contains('neno') || clean.contains('单个字')) key = 'uma_palavra';
    else if (clean.contains('empatia') || clean.contains('empathy') || clean.contains('empathie') || clean.contains('empatía') || clean.contains('nozwelo') || clean.contains('empatie') || clean.contains('huruma') || clean.contains('同理心')) key = 'empatia';
    else if (clean.contains('drama') || clean.contains('drame') || clean.contains('mizozo') || clean.contains('戏剧')) key = 'drama';
    else if (clean.contains('confidence') || clean.contains('autoconfiança') || clean.contains('confiance') || clean.contains('ukuzethemba') || clean.contains('selfvertroue') || clean.contains('kujiamini') || clean.contains('自信')) key = 'confidence';
    else if (clean.contains('kindness') || clean.contains('gentileza') || clean.contains('bienveillance') || clean.contains('amabilidad') || clean.contains('umusa') || clean.contains('ububele') || clean.contains('vriendelikheid') || clean.contains('wema') || clean.contains('善良')) key = 'kindness';
    else if (clean.contains('emotional') || clean.contains('emocional') || clean.contains('émotionnelle') || clean.contains('kwezemizwa') || clean.contains('emosionele') || clean.contains('kihisia') || clean.contains('情商')) key = 'emotional_intelligence';
    else if (clean.contains('sinceridade') || clean.contains('sincerity') || clean.contains('honesty') || clean.contains('sincérité') || clean.contains('sinceridad') || clean.contains('ubuqotho') || clean.contains('eerlikheid') || clean.contains('uaminifu') || clean.contains('真诚')) key = 'sincerity';
    else if (clean.contains('sentido de humor') || clean.contains('sense of humor') || clean.contains("sens de l'humour") || clean.contains('sentido del humor') || clean.contains('gevoel vir humor')) key = 'sense_of_humor';
    else if (clean.contains('degree') || clean.contains('licenciatura') || clean.contains('graduate') || clean.contains('diplôme') || clean.contains('título') || clean.contains('iziqu') || clean.contains('graad') || clean.contains('shahada') || clean.contains('本科') || clean.contains('superior')) key = 'graduate_degree';
    else if (clean.contains('socialmente') || clean.contains('socially') || clean.contains('socialement') || clean.contains('ngokwenhlalo') || clean.contains('sosiaal') || clean.contains('kijamii') || clean.contains('浅酌')) key = 'drinking_socially';
    else if ((clean.contains('não') && clean.contains('beb')) || (clean.contains('no') && clean.contains('drink')) || clean == 'no' || clean.contains('ne boit pas') || clean.contains('no bebo') || clean.contains('angiphuzi') || clean.contains('nie-drinker') || clean.contains('sinywi') || clean.contains('不饮酒')) key = 'drinking_no';
    else if (clean.contains('want kids') || clean.contains('aberto a ter') || clean.contains('quero ter') || clean.contains('veut des enfants') || clean.contains('quiero tener hijos') || clean.contains('ngifuna izingane') || clean.contains('wil kinders') || clean.contains('ninataka watoto') || clean.contains('要孩子')) key = 'want_kids';
    else if (clean.contains("don't have kids") || clean.contains('não tenho filhos') || clean.contains("n'a pas d'enfants") || clean.contains('no tengo hijos') || clean.contains('anginazo') || clean.contains('het nie kinders') || clean.contains('sina watoto') || clean.contains('无子女')) key = 'no_kids';
    else if (clean.contains('moderate') || clean.contains('moderado') || clean.contains('modéré') || clean.contains('okumaphakathi') || clean.contains('gematig') || clean.contains('msimamo wa kati') || clean.contains('温和')) key = 'moderate';
    else if (clean.contains('christian') || clean.contains('cristão') || clean.contains('cristao') || clean.contains('chrétien') || clean.contains('cristiano') || clean.contains('umkrestu') || clean.contains('christen') || clean.contains('mkristo') || clean.contains('基督')) key = 'christian';
    else if (clean.contains('espiritual') || clean.contains('spiritual') || clean.contains('spirituel') || clean.contains('kwezomoya') || clean.contains('spiriteel') || clean.contains('kiroho') || clean.contains('心灵')) key = 'spiritual';

    if (key != null && _tagsMap.containsKey(key)) {
      return _tagsMap[key]?[languageCode] ?? _tagsMap[key]?['en'] ?? raw;
    }
    return raw;
  }

  // --- Dynamic Profile Bio & Status Notes Localization ---
  static final Map<String, Map<String, String>> _biosMap = {
    'bio_amina': {
      'en': 'Interior Architect 🎨. Love Marrabenta energy, sunset on Costa do Sol with grilled prawns and genuine chats.',


      'pt': 'Arquiteta de Interiores 🎨. Amo a energia do Marrabenta, fins de tarde na Costa do Sol com camarão grelhado e boa conversa.',


      'fr': "Architecte d'intérieur 🎨. J'adore l'énergie du Marrabenta, les couchers de soleil à la Costa do Sol et les vraies discussions.",
      'es': 'Arquitecta de Interiores 🎨. Amo la energía del Marrabenta, las tardes en Costa do Sol con camarones y buena charla.',


      'zu': 'Umcwaningi Wezakhiwo 🎨. Ngithanda amandla e-Marrabenta, ukushona kwelanga eCosta do Sol nezingxoxo zangempela.',


      'xh': 'Umzobi Wezakhiwo 🎨. Ndiyayithanda i-Marrabenta, ukutshona kwelanga eCosta do Sol neengxoxo zokwenene.',


      'af': 'Binnenshuise Argitek 🎨. Lief vir Marrabenta-energie, sonsondergange by Costa do Sol en goeie gesprekke.',


      'sn': 'Mugadziri weDzimba 🎨. Ndinofarira simba reMarrabenta, kuvira kwezuva kuCosta do Sol nehurukuro dzakanaka.',


      'sw': 'Mbunifu wa Ndani 🎨. Ninapenda muziki wa Marrabenta, machweo ya jua ufukweni na mazungumzo ya kweli.',


      'zh': '室内建筑师 🎨。热爱 Marrabenta 音乐，海滩日落与真诚畅聊。',


    },
    'bio_kiara': {
      'en': 'Fashion Designer 👗. Passionate about Semba and Kizomba on weekends, sunsets in Luanda Island and authentic dates.',


      'pt': 'Designer de Moda 👗. Apaixonada por Semba e Kizomba ao fim de semana, pôr do sol na Ilha de Luanda e encontros genuínos.',


      'fr': 'Styliste de mode 👗. Passionnée par le Semba et la Kizomba le week-end, les couchers de soleil et les vraies rencontres.',


      'es': 'Diseñadora de Moda 👗. Apasionada por el Semba y la Kizomba el fin de semana, atardeceres y citas auténticas.',


      'zu': 'Umklami Wezingubo 👗. Ngithanda i-Semba ne-Kizomba ngezimpelasonto, ukushona kwelanga nokuhlangana kwangempela.',


      'xh': 'Ummyili Weempahla 👗. Ndithanda i-Semba ne-Kizomba ngeempelaveki, ukutshona kwelanga nokuhlangana kokwenene.',


      'af': 'Mode-ontwerper 👗. Passievol oor Semba en Kizomba op naweke, sonsondergange en egte afsprake.',


      'sn': 'Mugadziri weMbatya 👗. Ndinoda Semba neKizomba pakupera kwevhiki, kuvira kwezuva nekusangana kwechokwadi.',


      'sw': 'Mbunifu wa Mavazi 👗. Ninapenda Semba na Kizomba wikendi, machweo ya jua na uchumba wa kweli.',


      'zh': '时装设计师 👗。热爱周末的 Semba 与 Kizomba 舞蹈、海岛日落与真挚相聚。',


    },
    'bio_celma': {
      'en': 'Surgeon 🩺. Love ocean sounds at Macuti Beach, morning jogs, and laughing until your stomach hurts.',


      'pt': 'Médica Cirurgiã 🩺. Amante do som do mar na Praia do Macuti, corrida matinal e rir até a barriga doer.',


      'fr': "Chirurgienne 🩺. J'aime le bruit de l'océan, les footings matinaux et rire aux éclats.",
      'es': 'Cirujana 🩺. Amante del sonido del mar, correr por la mañana y reír hasta que duela el estómago.',


      'zu': 'Udokotela Ohlinzayo 🩺. Ngithanda umsindo wolwandle, ukugijima ekuseni nokuhleka kakhulu.',


      'xh': 'Ugqirha Wotyando 🩺. Ndithanda isandi solwandle, ukubaleka kusasa nokuhleka kakhulu.',


      'af': 'Chirurg 🩺. Lief vir seemusiek, oggenddraf en lag tot jou maag pyn.',


      'sn': 'Chiremba weKuvhiya 🩺. Ndinoda kurira kwegungwa, kumhanya mangwanani nekuseka zvikuru.',


      'sw': 'Daktari wa Upasuaji 🩺. Ninapenda sauti ya bahari, kukimbia asubuhi na kucheka kwa furaha.',


      'zh': '外科医生 🩺。喜欢大海的浪声、清晨慢跑与开怀大笑。',


    },
    'bio_weza': {
      'en': 'Culinary & Restaurant Entrepreneur 🍷. I adore peaceful ocean breezes, grilled fresh fish, and soulful music.',


      'pt': 'Empresária no ramo da restauração 🍷. Adoro a calmaria de Benguela, peixe grelhado e boa música lusófona.',


      'fr': 'Entrepreneure en restauration 🍷. Adore le calme marin, le poisson grillé et la bonne musique.',


      'es': 'Empresaria gastronómica 🍷. Me encanta la calma costera, el pescado a la parrilla y la buena música.',


      'zu': 'Usomabhizinisi wezokudla 🍷. Ngithanda ukuthula kolwandle, inhlanzi eyosiwe nomculo omnandi.',


      'xh': 'Usomashishini wokutya 🍷. Ndithanda ukuzola kolwandle, intlanzi eyojiweyo nomculo omnandi.',


      'af': 'Restauranteienaar 🍷. Lief vir rustige seelug, geroosterde vis en goeie musiek.',


      'sn': 'Muzvinabhizinesi wezvekudya 🍷. Ndinoda kugadzikana kwemahombekombe, hove dzakagochwa nemumhanzi wakanaka.',


      'sw': 'Mjasiriamali wa Migahawa 🍷. Ninapenda utulivu wa pwani, samaki wa kuchoma na muziki mzuri.',


      'zh': '餐饮创业家 🍷。喜爱海边的宁静惬意、烤鱼美食与动人音乐。',


    },
    'bio_zeneida': {
      'en': 'Journalist & Presenter 🎙️. Big fan of pristine beaches, rich cultural heritage, and deep connections.',


      'pt': 'Jornalista & Apresentadora 🎙️. Fã incondicional das praias de Nacala e da riqueza das Ilhas de Moçambique.',


      'fr': 'Journaliste & Présentatrice 🎙️. Passionnée par les plages sauvages et la richesse culturelle.',


      'es': 'Periodista y Presentadora 🎙️. Amante de las playas vírgenes y la riqueza cultural.',


      'zu': 'Intatheli Nomethuli 🎙️. Umlandeli omkhulu wamabhishi amahle namasiko acebile.',


      'xh': 'Intatheli Nomsasazi 🎙️. Ndithanda amabhinqa amahle nenkcubeko etyebileyo.',


      'af': 'Joernalis & Aanbieder 🎙️. Groot aanhanger van ongerepte strande en ryk kultuur.',


      'sn': 'Mutori wenhau 🎙️. Ndinoda mahombekombe akanaka netsika dzakapfuma.',


      'sw': 'Mwandishi wa Habari & Mtangazaji 🎙️. Mpenzi wa fukwe nzuri na urithi tajiri wa kitamaduni.',


      'zh': '记者与主持人 🎙️。热爱壮美海滩与深厚文化底蕴。',


    },
    'bio_euridice': {
      'en': 'Landscape Photographer 📸. Passionate about majestic mountain heights, crisp fresh air, and hot coffee.',


      'pt': 'Fotógrafa de paisagens 📸. Apaixonada pelas alturas da Leba, ar fresco das montanhas e café quente.',


      'fr': 'Photographe de paysages 📸. Passionnée par les hauteurs majestueuses, le grand air et le bon café.',


      'es': 'Fotógrafa de paisajes 📸. Apasionada por las montañas, el aire fresco y el café caliente.',


      'zu': 'Umthwebuli Wezithombe 📸. Ngithanda izintaba ezinhle, umoya omusha nekhofi elishisayo.',


      'xh': 'Umthwebuli Womhlaba 📸. Ndithanda iintaba eziphakamileyo, umoya opholileyo nekofu eshushu.',


      'af': 'Landskapfotograaf 📸. Passievol oor majestueuse bergpieke, vars lug en warm koffie.',


      'sn': 'Mufotori weZvisikwa 📸. Ndinoda makomo akakwirira, mweya mutsva nekofi inopisa.',


      'sw': 'Mpiga Picha wa Mazingira 📸. Ninapenda milima mirefu, hewa safi na kahawa moto.',


      'zh': '风光摄影师 📸。沉醉于壮丽山川、清新空气与醇香热咖啡。',


    },
    'bio_samira': {
      'en': 'Cultural Producer 🎶. Soulful music in the spirit, rhythm in my feet, and ocean breeze on my face.',


      'pt': 'Produtora Cultural 🎶. Morna na alma, Kizomba nos pés e brisa do mar no rosto.',


      'fr': 'Productrice culturelle 🎶. Musique dans l’âme, rythme dans les pieds et brise marine.',


      'es': 'Productora Cultural 🎶. Música en el alma, ritmo en los pies y brisa marina.',


      'zu': 'Umkhiqizi Wezamasiko 🎶. Umculo enhliziyweni, umdanso ezinyaweni nomoya wolwandle.',


      'xh': 'Umvelisi Wenkcubeko 🎶. Umculo emphefumlweni, umxhentso ezinyaweni nomoya wolwandle.',


      'af': 'Kultuurprodusent 🎶. Sielvolle musiek, ritme in my voete en seebries op my gesig.',


      'sn': 'Mugadziri weTsika 🎶. Mumhanzi pamweya, mutambo mutsoka nemhepo yegungwa.',


      'sw': 'Mzalishaji wa Utamaduni 🎶. Muziki moyoni, midundo miguuni na upepo wa bahari.',


      'zh': '文化活动制作人 🎶。音符流淌于心，舞步跃动于足，尽享海风拂面。',


    },
    'bio_beatriz': {
      'en': 'Veterinary Doctor 🐾. Passionate about acoustic music, river sunsets, and exploring the globe.',


      'pt': 'Médica veterinária 🐾. Apaixonada por fado, sunsets no Rio Tejo e viajar por todo o mundo.',


      'fr': 'Vétérinaire 🐾. Passionnée par la musique acoustique, les couchers de soleil et les voyages.',


      'es': 'Médica veterinaria 🐾. Apasionada por la música acústica, atardeceres y viajar por el mundo.',


      'zu': 'Udokotela Wezilwane 🐾. Ngithanda umculo, ukushona kwelanga nokuhamba umhlaba.',


      'xh': 'Ugqirha Wezilwanyana 🐾. Ndithanda umculo, ukutshona kwelanga nokuhambahamba ihlabathi.',


      'af': 'Veearts 🐾. Passievol oor akoestiese musiek, riviersonsondergange en wêreldreise.',


      'sn': 'Chiremba weMhuka 🐾. Ndinoda mumhanzi, kuvira kwezuva nekufamba pasirose.',


      'sw': 'Daktari wa Wanyama 🐾. Ninapenda muziki, machweo ya jua na kusafiri ulimwenguni.',


      'zh': '兽医专家 🐾。热爱原声音乐、日落美景与环球旅行。',


    },
    'bio_mariana': {
      'en': 'Data Engineer & beach athlete 🏖️. Upbeat music, beach every weekend, and high positive energy! 🚀',


      'pt': 'Engenheira de dados & atleta de praia 🏖️. Funk no talo, praia todo domingo e muita energia positiva! 🚀',


      'fr': 'Ingénieure de données & sportive 🏖️. Musique festive, plage le week-end et énergie positive ! 🚀',


      'es': 'Ingeniera de datos y atleta 🏖️. Música alegre, playa cada fin de semana y energía positiva! 🚀',


      'zu': 'Unjiniyela Wezedatha 🏖️. Umculo omnandi, ibhishi njalo ngezimpelasonto namandla amahle! 🚀',


      'xh': 'Injineli Yedatha 🏖️. Umculo omnandi, ulwandle rhoqo ngeempelaveki namandla amahle! 🚀',


      'af': 'Data-ingenieur & strandatleet 🏖️. Vrolike musiek, strand elke naweek en baie positiewe energie! 🚀',


      'sn': 'Injiniya weData 🏖️. Mumhanzi unonakidza, gungwa kupera kwevhiki nesimba rakanaka! 🚀',


      'sw': 'Mhandisi wa Data 🏖️. Muziki mzuri, ufukweni kila wikendi na nguvu chanya! 🚀',


      'zh': '数据工程师与沙滩运动健将 🏖️。热爱动感节拍、周末海滩与满满正能量！🚀',


    },
    'bio_ondina': {
      'en': 'Marine Biologist 📷. Gentle island life, lush nature, pure coffee, and love for marine biodiversity.',


      'pt': 'Bióloga marinha 📷. Leveza, ilha verde, café puro e amor pela biodiversidade lusófona.',


      'fr': 'Biologiste marine 📷. Douceur de vivre insulaire, nature verdoyante et amour des océans.',


      'es': 'Bióloga marina 📷. Vida isleña tranquila, naturaleza verde y amor por la biodiversidad marina.',


      'zu': 'Isazi Sezinto Zasolwandle 📷. Impilo yasesiqhingini, imvelo enhle nokuthanda ulwandle.',


      'xh': 'Ingcali Yasolwandle 📷. Ubomi baseziqithini, indalo entle nokuthanda ulwandle.',


      'af': 'Mariene Bioloog 📷. Rustige eilandlewe, groen natuur en liefde vir die oseaan.',


      'sn': 'Nyanzvi yeGungwa 📷. Hupenyu hwakagadzikana pachitsuwa nekuda zvisikwa zvemugungwa.',


      'sw': 'Mwanabiolojia wa Bahari 📷. Maisha ya kisiwani, mazingira asilia na upendo wa viumbe vya baharini.',


      'zh': '海洋生物学家 📷。崇尚恬静海岛生活、葱郁自然与海洋生物保护。',


    },
    'bio_aicha': {
      'en': 'Lawyer & Social Advocate 📚. Rich cultural perspectives, meaningful conversations, and sincere smiles.',


      'pt': 'Advogada & Ativista 📚. Riqueza cultural, conversas profundas e sorrisos sinceros.',


      'fr': 'Avocate & Militante 📚. Richesse culturelle, conversations profondes et sourires sincères.',


      'es': 'Abogada y Activista 📚. Riqueza cultural, conversaciones profundas y sonrisas sinceras.',


      'zu': 'Ummeli Nomgqugquzeli 📚. Amasiko acebile, izingxoxo ezijulile nokumamatheka kwangempela.',


      'xh': 'Igqwetha Nomatshini 📚. Inkcubeko etyebileyo, iincoko ezinzulu noncumo lokwenene.',


      'af': 'Prokureur & Aktivis 📚. Ryk kultuurperspektiewe, diep gesprekke en opregte glimlagte.',


      'sn': 'Gweta reMutemo 📚. Tsika dzakapfuma, hurukuro dzakadzama nekunyemwerera kwechokwadi.',


      'sw': 'Mwanasheria & Mtetezi 📚. Mtazamo tajiri wa kitamaduni, mazungumzo ya kina na tabasamu la kweli.',


      'zh': '执业律师与公益倡导者 📚。多元文化视角、深度对谈与真挚笑容。',


    },
    'bio_nelson': {
      'en': 'Civil Engineer & Musician 🎵. Lover of live rhythm, genuine laughter, and world travel.',


      'pt': 'Engenheiro civil & músico 🎵. Amante de Semba, boas risadas e viagens pelo mundo.',


      'fr': 'Ingénieur civil & musicien 🎵. Amoureux de rythmes live, de rires sincères et de voyages.',


      'es': 'Ingeniero civil y músico 🎵. Amante del ritmo en vivo, buenas risas y viajar por el mundo.',


      'zu': 'Unjiniyela Wezokwakha Nomculi 🎵. Uthanda umculo omnandi, ukuhleka nokuhamba umhlaba.',


      'xh': 'Injineli Yolwakhiwo Nomculi 🎵. Ndithanda umculo, ukuhleka nokuhamba ihlabathi.',


      'af': 'Siviele Ingenieur & Musikant 🎵. Lief vir lewendige ritmes, lekker lag en wêreldreise.',


      'sn': 'Injiniya weZvivakwa neMuimbi 🎵. Ndinoda mumhanzi, kuseka zvakanaka nekufamba pasirose.',


      'sw': 'Mhandisi wa Ujenzi & Mwanamuziki 🎵. Mpenzi wa midundo ya muziki, vicheko vya kweli na kusafiri ulimwenguni.',


      'zh': '土木工程师与音乐人 🎵。热爱现场律动、开怀畅笑与环球探索。',


    },
    'default_friendship': {
      'en': 'Looking for new friendships, positive connections, and meaningful chats. ✨',


      'pt': 'Estou em busca de novas amizades, boas conexões e conversas enriquecedoras. ✨',


      'fr': 'À la recherche de nouvelles amitiés, de belles connexions et de discussions inspirantes. ✨',


      'es': 'Buscando nuevas amistades, buenas conexiones y charlas enriquecedoras. ✨',


      'zu': 'Ngifuna abangane abasha, ubudlelwano obuhle nezingxoxo ezimnandi. ✨',


      'xh': 'Ndifuna abahlobo abatsha, ubudlelwane obuhle neencoko ezimnandi. ✨',


      'af': 'Op soek na nuwe vriendskappe, goeie konneksies en betekenisvolle gesprekke. ✨',


      'sn': 'Ndiri kutsvaga shamwari idzva, kudyidzana kwakanaka nehurukuro dzine musoro. ✨',


      'sw': 'Natafuta marafiki wapya, uhusiano mzuri na mazungumzo yenye maana. ✨',


      'zh': '寻找新朋友、美好共鸣与深度对话。✨',


    },
  };

  String localizeBio(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    final clean = raw.toLowerCase().trim();

    String? key;
    if (clean.contains('marrabenta') || clean.contains('arquiteta') || clean.contains('costa do sol') || clean.contains('interior architect')) {
      key = 'bio_amina';
    } else if (clean.contains('designer de moda') || clean.contains('fashion designer') || clean.contains('ilha de luanda')) {
      key = 'bio_kiara';
    } else if (clean.contains('cirurgiã') || clean.contains('cirurgia') || clean.contains('surgeon') || clean.contains('macuti')) {
      key = 'bio_celma';
    } else if (clean.contains('restauração') || clean.contains('culinary') || clean.contains('benguela') || clean.contains('restaurante')) {
      key = 'bio_weza';
    } else if (clean.contains('jornalista') || clean.contains('journalist') || clean.contains('nacala')) {
      key = 'bio_zeneida';
    } else if (clean.contains('fotógrafa') || clean.contains('photographer') || clean.contains('leba')) {
      key = 'bio_euridice';
    } else if (clean.contains('produtora') || clean.contains('cultural producer') || clean.contains('morna')) {
      key = 'bio_samira';
    } else if (clean.contains('veterinária') || clean.contains('veterinary') || clean.contains('tejo')) {
      key = 'bio_beatriz';
    } else if (clean.contains('engenheira de dados') || clean.contains('data engineer') || clean.contains('ipanema')) {
      key = 'bio_mariana';
    } else if (clean.contains('bióloga marinha') || clean.contains('marine biologist') || clean.contains('são tomé')) {
      key = 'bio_ondina';
    } else if (clean.contains('advogada') || clean.contains('lawyer') || clean.contains('djaló')) {
      key = 'bio_aicha';
    } else if (clean.contains('engenheiro civil') || clean.contains('civil engineer') || clean.contains('músico') || clean.contains('musician')) {
      key = 'bio_nelson';
    } else if (clean.contains('amizade') || clean.contains('friendship') || clean.contains('novas amizades') || clean.contains('novos amigos')) {
      key = 'default_friendship';
    }

    if (key != null && _biosMap.containsKey(key)) {
      return _biosMap[key]?[languageCode] ?? _biosMap[key]?['en'] ?? raw;
    }

    // Dynamic status note replacement if it matches standard patterns like "From Maputo, Mozambique"
    if (clean.startsWith('from ') || clean.startsWith('de ') || clean.startsWith('d’')) {
      final parts = raw.split(',');
      if (parts.length >= 2) {
        final city = parts[0].replaceAll(RegExp(r'^(From|De|D’)\s+', caseSensitive: false), '').trim();
        final country = parts.sublist(1).join(',').trim();
        final locCountry = localizeCountry(country);
        if (languageCode == 'pt') return 'De $city, $locCountry.';
        if (languageCode == 'fr') return 'De $city, $locCountry.';
        if (languageCode == 'es') return 'De $city, $locCountry.';
        if (languageCode == 'zu') return 'Uvela e-$city, $locCountry.';
        if (languageCode == 'xh') return 'Uvela e-$city, $locCountry.';
        if (languageCode == 'af') return 'Van $city, $locCountry.';
        if (languageCode == 'sn') return 'Anobva ku$city, $locCountry.';
        if (languageCode == 'sw') return 'Kutoka $city, $locCountry.';
        if (languageCode == 'zh') return '来自 $city, $locCountry。';
        return 'From $city, $locCountry.';
      }
    }

    return raw;
  }

  // --- Countries Localization ---
  static final Map<String, Map<String, String>> _countriesMap = {
    'worldwide': {
      'en': 'Worldwide / Global 🌍',


      'pt': 'Mundial / Global 🌍',


      'fr': 'Monde Entier / Global 🌍',


      'es': 'Mundial / Global 🌍',


      'zu': 'Umhlaba Wonke 🌍',


      'xh': 'Ihlabathi Lonke 🌍',


      'af': 'Wêreldwyd / Globaal 🌍',


      'sn': 'Pasirose 🌍',


      'sw': 'Dunia Nzima 🌍',


      'zh': '全球 / 国际 🌍',


    },
    'south_africa': {
      'en': 'South Africa 🇿🇦',


      'pt': 'África do Sul 🇿🇦',


      'fr': 'Afrique du Sud 🇿🇦',


      'es': 'Sudáfrica 🇿🇦',


      'zu': 'iNingizimu Afrika 🇿🇦',


      'xh': 'uMzantsi Afrika 🇿🇦',


      'af': 'Suid-Afrika 🇿🇦',


      'sn': 'South Africa 🇿🇦',


      'sw': 'Afrika Kusini 🇿🇦',


      'zh': '南非 🇿🇦',


    },
    'mozambique': {
      'en': 'Mozambique 🇲🇿',


      'pt': 'Moçambique 🇲🇿',


      'fr': 'Mozambique 🇲🇿',


      'es': 'Mozambique 🇲🇿',


      'zu': 'iMozambique 🇲🇿',


      'xh': 'iMozambique 🇲🇿',


      'af': 'Mosambiek 🇲🇿',


      'sn': 'Mozambique 🇲🇿',


      'sw': 'Msumbiji 🇲🇿',


      'zh': '莫桑比克 🇲🇿',


    },
    'angola': {
      'en': 'Angola 🇦🇴',


      'pt': 'Angola 🇦🇴',


      'fr': 'Angola 🇦🇴',


      'es': 'Angola 🇦🇴',


      'zu': 'i-Angola 🇦🇴',


      'xh': 'i-Angola 🇦🇴',


      'af': 'Angola 🇦🇴',


      'sn': 'Angola 🇦🇴',


      'sw': 'Angola 🇦🇴',


      'zh': '安哥拉 🇦🇴',


    },
    'brazil': {
      'en': 'Brazil 🇧🇷',


      'pt': 'Brasil 🇧🇷',


      'fr': 'Brésil 🇧🇷',


      'es': 'Brasil 🇧🇷',


      'zu': 'i-Brazil 🇧🇷',


      'xh': 'i-Brazil 🇧🇷',


      'af': 'Brasilië 🇧🇷',


      'sn': 'Brazil 🇧🇷',


      'sw': 'Brazil 🇧🇷',


      'zh': '巴西 🇧🇷',


    },
    'portugal': {
      'en': 'Portugal 🇵🇹',


      'pt': 'Portugal 🇵🇹',


      'fr': 'Portugal 🇵🇹',


      'es': 'Portugal 🇵🇹',


      'zu': 'i-Portugal 🇵🇹',


      'xh': 'i-Portugal 🇵🇹',


      'af': 'Portugal 🇵🇹',


      'sn': 'Portugal 🇵🇹',


      'sw': 'Ureno 🇵🇹',


      'zh': '葡萄牙 🇵🇹',


    },
    'cabo_verde': {
      'en': 'Cape Verde 🇨🇻',


      'pt': 'Cabo Verde 🇨🇻',


      'fr': 'Cap-Vert 🇨🇻',


      'es': 'Cabo Verde 🇨🇻',


      'zu': 'i-Cape Verde 🇨🇻',


      'xh': 'i-Cape Verde 🇨🇻',


      'af': 'Kaap Verde 🇨🇻',


      'sn': 'Cape Verde 🇨🇻',


      'sw': 'Rasi Kijani 🇨🇻',


      'zh': '佛得角 🇨🇻',


    },
    'sao_tome': {
      'en': 'Sao Tome & Principe 🇸🇹',


      'pt': 'São Tomé e Príncipe 🇸🇹',


      'fr': 'Sao Tomé-et-Principe 🇸🇹',


      'es': 'Santo Tomé y Príncipe 🇸🇹',


      'zu': 'i-São Tomé 🇸🇹',


      'xh': 'i-São Tomé 🇸🇹',


      'af': 'São Tomé en Príncipe 🇸🇹',


      'sn': 'São Tomé 🇸🇹',


      'sw': 'Sao Tome na Principe 🇸🇹',


      'zh': '圣多美和普林西比 🇸🇹',


    },
    'guinea_bissau': {
      'en': 'Guinea-Bissau 🇬🇼',


      'pt': 'Guiné-Bissau 🇬🇼',


      'fr': 'Guinée-Bissau 🇬🇼',


      'es': 'Guinea-Bisáu 🇬🇼',


      'zu': 'i-Guinea-Bissau 🇬🇼',


      'xh': 'i-Guinea-Bissau 🇬🇼',


      'af': 'Guinee-Bissau 🇬🇼',


      'sn': 'Guinea-Bissau 🇬🇼',


      'sw': 'Ginebisau 🇬🇼',


      'zh': '几内亚比绍 🇬🇼',


    },
    'timor_leste': {
      'en': 'East Timor 🇹🇱',


      'pt': 'Timor-Leste 🇹🇱',


      'fr': 'Timor oriental 🇹🇱',


      'es': 'Timor Oriental 🇹🇱',


      'zu': 'i-East Timor 🇹🇱',


      'xh': 'i-East Timor 🇹🇱',


      'af': 'Oos-Timor 🇹🇱',


      'sn': 'East Timor 🇹🇱',


      'sw': 'Timor ya Mashariki 🇹🇱',


      'zh': '东帝汶 🇹🇱',


    },
    'united_states': {
      'en': 'United States 🇺🇸',


      'pt': 'Estados Unidos 🇺🇸',


      'fr': 'États-Unis 🇺🇸',


      'es': 'Estados Unidos 🇺🇸',


      'zu': 'iMelika 🇺🇸',


      'xh': 'iMelika 🇺🇸',


      'af': 'Verenigde State 🇺🇸',


      'sn': 'United States 🇺🇸',


      'sw': 'Marekani 🇺🇸',


      'zh': '美国 🇺🇸',


    },
    'united_kingdom': {
      'en': 'United Kingdom 🇬🇧',


      'pt': 'Reino Unido 🇬🇧',


      'fr': 'Royaume-Uni 🇬🇧',


      'es': 'Reino Unido 🇬🇧',


      'zu': 'i-United Kingdom 🇬🇧',


      'xh': 'i-United Kingdom 🇬🇧',


      'af': 'Verenigde Koninkryk 🇬🇧',


      'sn': 'United Kingdom 🇬🇧',


      'sw': 'Uingereza 🇬🇧',


      'zh': '英国 🇬🇧',


    },
    'france': {
      'en': 'France 🇫🇷',


      'pt': 'França 🇫🇷',


      'fr': 'France 🇫🇷',


      'es': 'Francia 🇫🇷',


      'zu': 'iFulansi 🇫🇷',


      'xh': 'iFransi 🇫🇷',


      'af': 'Frankryk 🇫🇷',


      'sn': 'France 🇫🇷',


      'sw': 'Ufaransa 🇫🇷',


      'zh': '法国 🇫🇷',


    },
    'germany': {
      'en': 'Germany 🇩🇪',


      'pt': 'Alemanha 🇩🇪',


      'fr': 'Allemagne 🇩🇪',


      'es': 'Alemania 🇩🇪',


      'zu': 'iJalimane 🇩🇪',


      'xh': 'iJamani 🇩🇪',


      'af': 'Duitsland 🇩🇪',


      'sn': 'Germany 🇩🇪',


      'sw': 'Ujerumani 🇩🇪',


      'zh': '德国 🇩🇪',


    },
    'spain': {
      'en': 'Spain 🇪🇸',


      'pt': 'Espanha 🇪🇸',


      'fr': 'Espagne 🇪🇸',


      'es': 'España 🇪🇸',


      'zu': 'i-Spain 🇪🇸',


      'xh': 'i-Spain 🇪🇸',


      'af': 'Spanje 🇪🇸',


      'sn': 'Spain 🇪🇸',


      'sw': 'Uhispania 🇪🇸',


      'zh': '西班牙 🇪🇸',


    },
    'china': {
      'en': 'China 🇨🇳',


      'pt': 'China 🇨🇳',


      'fr': 'Chine 🇨🇳',


      'es': 'China 🇨🇳',


      'zu': 'iShayina 🇨🇳',


      'xh': 'iTshayina 🇨🇳',


      'af': 'China 🇨🇳',


      'sn': 'China 🇨🇳',


      'sw': 'China 🇨🇳',


      'zh': '中国 🇨🇳',


    },
    'zimbabwe': {
      'en': 'Zimbabwe 🇿🇼',


      'pt': 'Zimbabué 🇿🇼',


      'fr': 'Zimbabwe 🇿🇼',


      'es': 'Zimbabue 🇿🇼',


      'zu': 'iZimbabwe 🇿🇼',


      'xh': 'iZimbabwe 🇿🇼',


      'af': 'Zimbabwe 🇿🇼',


      'sn': 'Zimbabwe 🇿🇼',


      'sw': 'Zimbabwe 🇿🇼',


      'zh': '津巴布韦 🇿🇼',


    },
    'botswana': {
      'en': 'Botswana 🇧🇼',


      'pt': 'Botsuana 🇧🇼',


      'fr': 'Botswana 🇧🇼',


      'es': 'Botsuana 🇧🇼',


      'zu': 'iBotswana 🇧🇼',


      'xh': 'iBotswana 🇧🇼',


      'af': 'Botswana 🇧🇼',


      'sn': 'Botswana 🇧🇼',


      'sw': 'Botswana 🇧🇼',


      'zh': '博茨瓦纳 🇧🇼',


    },
    'namibia': {
      'en': 'Namibia 🇳🇦',


      'pt': 'Namíbia 🇳🇦',


      'fr': 'Namibie 🇳🇦',


      'es': 'Namibia 🇳🇦',


      'zu': 'iNamibia 🇳🇦',


      'xh': 'iNamibia 🇳🇦',


      'af': 'Namibië 🇳🇦',


      'sn': 'Namibia 🇳🇦',


      'sw': 'Namibia 🇳🇦',


      'zh': '纳米比亚 🇳🇦',


    },
  };

  String localizeCountry(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    final clean = raw.toLowerCase().trim();

    String? key;
    if (clean.contains('worldwide') || clean.contains('global') || clean.contains('mundial') || clean.contains('monde') || clean.contains('umhlaba') || clean.contains('ihlabathi') || clean.contains('wêreldwyd') || clean.contains('pasirose') || clean.contains('dunia') || clean.contains('全球')) key = 'worldwide';
    else if (clean.contains('south africa') || clean.contains('áfrica do sul') || clean.contains('africa do sul') || clean.contains('afrique du sud') || clean.contains('sudáfrica') || clean.contains('iningizimu') || clean.contains('umzantsi') || clean.contains('suid-afrika') || clean.contains('afrika kusini') || clean.contains('南非')) key = 'south_africa';
    else if (clean.contains('moçambique') || clean.contains('mozambique') || clean.contains('mosambiek') || clean.contains('msumbiji') || clean.contains('莫桑比克')) key = 'mozambique';
    else if (clean.contains('angola') || clean.contains('安哥拉')) key = 'angola';
    else if (clean.contains('brasil') || clean.contains('brazil') || clean.contains('brésil') || clean.contains('brasilië') || clean.contains('巴西')) key = 'brazil';
    else if (clean.contains('portugal') || clean.contains('ureno') || clean.contains('葡萄牙')) key = 'portugal';
    else if (clean.contains('cabo verde') || clean.contains('cape verde') || clean.contains('cap-vert') || clean.contains('kaap verde') || clean.contains('rasi kijani') || clean.contains('佛得角')) key = 'cabo_verde';
    else if (clean.contains('são tomé') || clean.contains('sao tome') || clean.contains('santo tomé') || clean.contains('圣多美')) key = 'sao_tome';
    else if (clean.contains('guiné-bissau') || clean.contains('guinea-bissau') || clean.contains('guinée-bissau') || clean.contains('guinea-bisáu') || clean.contains('guinee-bissau') || clean.contains('ginebisau') || clean.contains('几内亚比绍')) key = 'guinea_bissau';
    else if (clean.contains('timor') || clean.contains('东帝汶')) key = 'timor_leste';
    else if (clean.contains('united states') || clean.contains('estados unidos') || clean.contains('états-unis') || clean.contains('imelika') || clean.contains('verenigde state') || clean.contains('marekani') || clean.contains('美国')) key = 'united_states';
    else if (clean.contains('united kingdom') || clean.contains('reino unido') || clean.contains('royaume-uni') || clean.contains('verenigde koninkryk') || clean.contains('uingereza') || clean.contains('英国')) key = 'united_kingdom';
    else if (clean.contains('france') || clean.contains('frança') || clean.contains('francia') || clean.contains('ifulansi') || clean.contains('ifransi') || clean.contains('frankryk') || clean.contains('ufaransa') || clean.contains('法国')) key = 'france';
    else if (clean.contains('germany') || clean.contains('alemanha') || clean.contains('allemagne') || clean.contains('alemania') || clean.contains('ijalimane') || clean.contains('ijamani') || clean.contains('duitsland') || clean.contains('ujerumani') || clean.contains('德国')) key = 'germany';
    else if (clean.contains('spain') || clean.contains('espanha') || clean.contains('espagne') || clean.contains('españa') || clean.contains('spanje') || clean.contains('uhispania') || clean.contains('西班牙')) key = 'spain';
    else if (clean.contains('china') || clean.contains('chine') || clean.contains('ishayina') || clean.contains('itshayina') || clean.contains('中国')) key = 'china';
    else if (clean.contains('zimbabwe') || clean.contains('zimbabué') || clean.contains('zimbabue') || clean.contains('津巴布韦')) key = 'zimbabwe';
    else if (clean.contains('botswana') || clean.contains('botsuana') || clean.contains('博茨瓦纳')) key = 'botswana';
    else if (clean.contains('namibia') || clean.contains('namíbia') || clean.contains('namibie') || clean.contains('namibië') || clean.contains('纳米比亚')) key = 'namibia';

    if (key != null && _countriesMap.containsKey(key)) {
      return _countriesMap[key]?[languageCode] ?? _countriesMap[key]?['en'] ?? raw;
    }
    return raw;
  }



  // --- City & Interest Localization Helpers ---
  String localizeCity(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    return raw.trim();
  }

  String localizeInterest(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    return localizeTag(raw);
  }


  // --- City & Interest Localization Helpers ---
  String localizeCity(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    return raw.trim();
  }

  String localizeInterest(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    return localizeTag(raw);
  }


  // --- City & Interest Localization Helpers ---
  String localizeCity(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    return raw.trim();
  }

  String localizeInterest(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    return localizeTag(raw);
  }


  // --- City & Interest Localization Helpers ---
  String localizeCity(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    return raw.trim();
  }

  String localizeInterest(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    return localizeTag(raw);
  }


  // --- City & Interest Localization Helpers ---
  String localizeCity(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    return raw.trim();
  }

  String localizeInterest(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    return localizeTag(raw);
  }


  // --- City & Interest Localization Helpers ---
  String localizeCity(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    return raw.trim();
  }

  String localizeInterest(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    return localizeTag(raw);
  }


  // --- City & Interest Localization Helpers ---
  String localizeCity(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    return raw.trim();
  }

  String localizeInterest(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    return localizeTag(raw);
  }


  // --- City & Interest Localization Helpers ---
  String localizeCity(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    return raw.trim();
  }

  String localizeInterest(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    return localizeTag(raw);
  }


  // --- City & Interest Localization Helpers ---
  String localizeCity(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    return raw.trim();
  }

  String localizeInterest(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    return localizeTag(raw);
  }


  // --- City & Interest Localization Helpers ---
  String localizeCity(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    return raw.trim();
  }

  String localizeInterest(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    return localizeTag(raw);
  }


  // --- City & Interest Localization Helpers ---
  String localizeCity(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    return raw.trim();
  }

  String localizeInterest(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    return localizeTag(raw);
  }


  // --- City & Interest Localization Helpers ---
  String localizeCity(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    return raw.trim();
  }

  String localizeInterest(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    return localizeTag(raw);
  }


  // --- City & Interest Localization Helpers ---
  String localizeCity(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    return raw.trim();
  }

  String localizeInterest(String? raw) {
    if (raw == null || raw.trim().isEmpty) return '';
    return localizeTag(raw);
  }

  // --- Notifications Real-Time Dynamic Localization ---
  String formatTimeAgo(DateTime dateTime) {
    final now = DateTime.now();
    final difference = now.difference(dateTime);

    if (difference.inSeconds < 60) {
      return get('time_now');
    } else if (difference.inMinutes < 60) {
      return get('time_ago_m').replaceAll('{n}', '${difference.inMinutes}');
    } else if (difference.inHours < 24) {
      return get('time_ago_h').replaceAll('{n}', '${difference.inHours}');
    } else if (difference.inDays == 1) {
      return get('time_yesterday');
    } else if (difference.inDays < 7) {
      return get('time_ago_d').replaceAll('{n}', '${difference.inDays}');
    } else {
      return '${dateTime.day}/${dateTime.month}';
    }
  }

  String localizeNotificationTitle(String? title, {String? type, String? userName}) {
    if (title == null || title.trim().isEmpty) return get('notifications_title');
    final clean = title.toLowerCase().trim();

    if (clean.contains('deu match') || clean.contains('match!') || type == 'match') {
      return get('notif_title_match');
    }
    if (clean.contains('nova mensagem') || clean.contains('new message') || clean.contains('nouveau message') || type == 'chat') {
      final name = userName ?? _extractNameFromTitle(title) ?? '';
      if (name.isNotEmpty) {
        return get('notif_title_message').replaceAll('{name}', name);
      }
      return get('notif_title_message').replaceAll('de {name}', '').replaceAll('from {name}', '').replaceAll('{name}', '').trim();
    }
    if (clean.contains('visitou') || clean.contains('visited') || type == 'profile_visit') {
      return get('notif_title_visit');
    }
    if (clean.contains('gostaram do teu') || clean.contains('liked your profile') || type == 'profile_like') {
      return get('notif_title_like');
    }
    if (clean.contains('novo interesse') || clean.contains('new interest') || type == 'indirect_interest' || type == 'interest') {
      return get('notif_title_interest');
    }
    if (clean.contains('afinidade alta') || clean.contains('high affinity') || type == 'high_affinity') {
      return get('notif_title_affinity');
    }
    if (clean.contains('novos perfis em') || clean.contains('new profiles in') || type == 'new_profiles') {
      final loc = _extractLocationFromBody(title);
      if (loc != null && loc.isNotEmpty) {
        return get('notif_title_city_profiles').replaceAll('{loc}', localizeCity(loc));
      }
      return get('notif_title_city_profiles').replaceAll('{loc}', '').trim();
    }
    if (clean.contains('sintonia detectada') || clean.contains('cultural') || type == 'cultural_affinity') {
      return get('notif_title_cultural');
    }
    if (clean.contains('olhar para ti') || clean.contains('looking at you') || type == 'curiosity_mystery') {
      return get('notif_title_curiosity');
    }
    if (clean.contains('conversa morrer') || clean.contains('anti_vacuo') || type == 'anti_vacuo') {
      return get('notif_title_antivacuo');
    }
    if (clean.contains('radar de conexões') || clean.contains('connection radar') || type == 'city_peak') {
      final loc = _extractLocationFromBody(title);
      if (loc != null && loc.isNotEmpty) {
        return get('notif_title_radar').replaceAll('{loc}', localizeCity(loc));
      }
      return get('notif_title_radar').replaceAll('{loc}', '').trim();
    }
    if (clean.contains('bónus diário') || clean.contains('daily match bonus') || type == 'daily_reward') {
      return get('notif_title_daily_bonus');
    }
    if (clean.contains('3x mais likes') || clean.contains('3x more likes') || type == 'photo_suggestion') {
      return get('notif_title_photo_tip');
    }
    if (clean.contains('dá match hoje') || clean.contains('sparkmatch today') || type == 'retention') {
      return get('notif_title_retention');
    }
    if (clean.contains('pro') || clean.contains('vip') || clean.contains('premium')) {
      return get('notif_title_pro_activated');
    }

    return title;
  }

  String? _extractNameFromTitle(String title) {
    final match = RegExp(r'(?:de|from|de la parte de|ngokuka)\s+([A-Za-zÀ-ÿ\s]+)', caseSensitive: false).firstMatch(title);
    if (match != null) {
      return match.group(1)?.trim();
    }
    return null;
  }

  String localizeNotificationBody(String? body, {Map<String, dynamic>? data}) {
    if (body == null || body.trim().isEmpty) return '';
    final clean = body.trim();
    final lower = clean.toLowerCase();

    final userName = data?['userName'] as String? ?? _extractNameFromBody(clean);
    final location = data?['location'] as String? ?? data?['city'] as String? ?? _extractLocationFromBody(clean);
    final affinity = data?['affinity'] as String? ?? '98';
    final count = data?['count'] as String? ?? '5';
    final interest = data?['interest'] as String? ?? 'Kizomba & Viagens';

    // 1. Match body
    if (lower.contains('gostaram um do outro') || (lower.contains('match') && lower.contains('mensagem'))) {
      final name = userName ?? '';
      return get('notif_body_match').replaceAll('{name}', name);
    }

    // 2. Attention
    if (lower.contains('prestes atenção') || lower.contains('wants your attention')) {
      final name = userName ?? '';
      return get('notif_body_attention').replaceAll('{name}', name);
    }

    // 3. Looked at profile
    if (lower.contains('esteve a olhar para o teu perfil') || lower.contains('was checking out your profile')) {
      final name = userName ?? '';
      final loc = location != null ? localizeCity(location) : '';
      return get('notif_body_viewed_profile').replaceAll('{name}', name).replaceAll('{loc}', loc);
    }

    // 4. Secret like
    if (lower.contains('like secreto') || lower.contains('secretly liked')) {
      final loc = location != null ? localizeCity(location) : '';
      return get('notif_body_secret_like').replaceAll('{loc}', loc);
    }

    // 5. Spark of interest
    if (lower.contains('sinal de interesse') || lower.contains('spark of interest')) {
      final name = userName ?? '';
      return get('notif_body_spark_interest').replaceAll('{name}', name);
    }

    // 6. Irresistible
    if (lower.contains('irresistível') || lower.contains('irresistible')) {
      final name = userName ?? '';
      return get('notif_body_irresistible').replaceAll('{name}', name);
    }

    // 7. Profile peek / visit
    if (lower.contains('visitar o teu perfil') || lower.contains('visited your profile')) {
      final name = userName ?? '';
      return get('notif_body_profile_peek').replaceAll('{name}', name);
    }

    // 8. Profile like
    if (lower.contains('gostou do teu perfil') || lower.contains('liked your profile')) {
      final name = userName ?? '';
      return get('notif_body_someone_liked').replaceAll('{name}', name);
    }

    // 9. High affinity
    if (lower.contains('afinidade está perto') || lower.contains('affinity is near')) {
      final loc = location != null ? localizeCity(location) : '';
      return get('notif_body_high_affinity').replaceAll('{affinity}', affinity).replaceAll('{loc}', loc);
    }

    // 10. New profiles in city
    if (lower.contains('perfis adicionados em') || lower.contains('new profiles added in')) {
      final loc = location != null ? localizeCity(location) : '';
      return get('notif_body_new_profiles').replaceAll('{count}', count).replaceAll('{loc}', loc);
    }

    // 11. Cultural vibe
    if (lower.contains('partilham a mesma vibe') || lower.contains('share the same vibe')) {
      final name = userName ?? '';
      return get('notif_body_cultural_vibe').replaceAll('{name}', name).replaceAll('{interest}', localizeInterest(interest));
    }

    // 12. Cultural goal
    if (lower.contains('encontrámos alguém em') || lower.contains('found someone in')) {
      final loc = location != null ? localizeCity(location) : '';
      return get('notif_body_cultural_goal').replaceAll('{loc}', loc);
    }

    // 13. Cultural interest
    if (lower.contains('e acabou de ver o teu perfil') || lower.contains('just saw your profile')) {
      final name = userName ?? '';
      return get('notif_body_cultural_interest').replaceAll('{name}', name).replaceAll('{interest}', localizeInterest(interest));
    }

    // 14. Cultural authentic
    if (lower.contains('conexão cultural autêntica') || lower.contains('authentic connection')) {
      final name = userName ?? '';
      return get('notif_body_cultural_authentic').replaceAll('{name}', name);
    }

    // 15. Curiosity 30s
    if (lower.contains('30 segundos') || lower.contains('30 seconds')) {
      return get('notif_body_curiosity_30s');
    }

    // 16. VIP Like
    if (lower.contains('like vip') || lower.contains('vip like')) {
      final loc = location != null ? localizeCity(location) : '';
      return get('notif_body_vip_like').replaceAll('{loc}', loc);
    }

    // 17. Chemistry 98
    if (lower.contains('química') || lower.contains('chemistry')) {
      return get('notif_body_chemistry_98');
    }

    // 18. Charm hint
    if (lower.contains('sinal de charme') || lower.contains('charming hint')) {
      final name = userName ?? '';
      final loc = location != null ? localizeCity(location) : '';
      return get('notif_body_charm_hint').replaceAll('{name}', name).replaceAll('{loc}', loc);
    }

    // 19. Chat spark
    if (lower.contains('precisa de faísca') || lower.contains('needs a spark')) {
      final name = userName ?? '';
      return get('notif_body_chat_spark').replaceAll('{name}', name);
    }

    // 20. Chat momentum
    if (lower.contains('não deixes o clima arrefecer') || lower.contains('keep the momentum going')) {
      final name = userName ?? '';
      return get('notif_body_chat_momentum').replaceAll('{name}', name);
    }

    // 21. Chat 24h
    if (lower.contains('24h para enviar a primeira mensagem') || lower.contains('24h to send the first message')) {
      return get('notif_body_chat_24h');
    }

    // 22. Chat question
    if (lower.contains('fez uma pergunta no chat') || lower.contains('asked a question in chat')) {
      final name = userName ?? '';
      return get('notif_body_chat_question').replaceAll('{name}', name);
    }

    // 23. Radar buzz
    if (lower.contains('está a ferver hoje') || lower.contains('buzzing today')) {
      final loc = location != null ? localizeCity(location) : '';
      return get('notif_body_radar_buzz').replaceAll('{loc}', loc);
    }

    // 24. Radar afternoon
    if (lower.contains('fim de tarde perfeito') || lower.contains('sunset vibes') || lower.contains('perfect afternoon')) {
      return get('notif_body_radar_afternoon');
    }

    // 25. Radar passport
    if (lower.contains('passaporte cplp') || lower.contains('passaporte global') || lower.contains('global passport')) {
      final loc = location != null ? localizeCity(location) : '';
      return get('notif_body_radar_passport').replaceAll('{loc}', loc);
    }

    // 26. Radar weekend
    if (lower.contains('fim de semana no dá match') || lower.contains('weekend vibes') || lower.contains('sexta-feira à noite')) {
      return get('notif_body_radar_weekend');
    }

    // 27. Swipes refreshed
    if (lower.contains('swipes diários foram renovados') || lower.contains('daily swipes are refreshed')) {
      return get('notif_body_swipes_refreshed');
    }

    // 28. Trending
    if (lower.contains('está a fazer sucesso') || lower.contains('profile is trending')) {
      return get('notif_body_profile_trending');
    }

    // 29. Photo tip
    if (lower.contains('adicionar mais uma foto aumenta os teus matches') || lower.contains('adding one more photo increases')) {
      return get('notif_body_photo_tip');
    }

    // 30. Radar gift
    if (lower.contains('presente do dia') || lower.contains('gift of the day')) {
      return get('notif_body_radar_gift');
    }

    // 31. Photo update
    if (lower.contains('atualiza a tua foto de perfil') || lower.contains('update your profile photo')) {
      return get('notif_body_photo_update');
    }

    // 32. Retention nearby
    if (lower.contains('novos perfis autênticos perto de ti em')) {
      final loc = location != null ? localizeCity(location) : '';
      return get('notif_body_retention_nearby').replaceAll('{loc}', loc);
    }

    // 33. Retention waiting
    if (lower.contains('novas conexões estão à tua espera hoje')) {
      return get('notif_body_retention_waiting');
    }

    // 34. Retention serious
    if (lower.contains('está à procura de conversas sérias')) {
      final loc = location != null ? localizeCity(location) : '';
      return get('notif_body_retention_serious').replaceAll('{loc}', loc);
    }

    // 35. Retention visitors
    if (lower.contains('tens novos visitantes no teu perfil hoje')) {
      return get('notif_body_retention_visitors');
    }

    // 36. Pro activated
    if (lower.contains('vip') || lower.contains('premium') || lower.contains('pro ativado') || lower.contains('subscrição')) {
      return get('notif_body_pro_activated');
    }

    return body;
  }

  String? _extractNameFromBody(String body) {
    final match = RegExp(r'^(?:Tu e\s+(?:o|a)\s+|O\s+|A\s+)?([A-ZÁÉÍÓÚÂÊÔÃÕÇ][a-záéíóúâêôãõç]+)', caseSensitive: false).firstMatch(body);
    if (match != null) {
      final candidate = match.group(1);
      if (candidate != null && !['Tu', 'Você', 'Alguém', 'Há', 'Novos', 'Não', 'Tens', 'Os', 'O', 'A', 'Recebeste', 'Conexão', 'Passaporte', 'Fim', 'Sexta-feira', 'Presente', 'Atualiza', 'Dica'].contains(candidate)) {
        return candidate;
      }
    }
    return null;
  }

  String? _extractLocationFromBody(String body) {
    final match = RegExp(r'(?:em|de|in|in)\s+([A-ZÁÉÍÓÚÂÊÔÃÕÇ][a-záéíóúâêôãõç]+(?:\s+[A-ZÁÉÍÓÚÂÊÔÃÕÇ][a-záéíóúâêôãõç]+)?)', caseSensitive: false).firstMatch(body);
    if (match != null) {
      return match.group(1);
    }
    return null;
  }

  String localizeBadge(String? badge) {
    if (badge == null || badge.trim().isEmpty) return get('pro_free');
    final clean = badge.toLowerCase();
    if (clean.contains('super admin') || clean.contains('admin')) {
      return get('super_admin');
    }
    if (clean.contains('pro') || clean.contains('premium') || clean.contains('vip')) {
      return get('pro_active');
    }
    if (clean.contains('verificado') || clean.contains('verified')) {
      return get('verified_member');
    }
    return get('pro_free');
  }
}

final appTranslationsProvider = Provider<AppTranslations>((ref) {
  final locale = ref.watch(appLocaleProvider);
  return AppTranslations(locale.languageCode);
});
'''

with open('lib/core/localization/app_language_provider.dart', 'w', encoding='utf-8') as f:
    f.write(translations_code)

print("Successfully updated lib/core/localization/app_language_provider.dart with all 10 languages!")
