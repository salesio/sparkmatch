import 'package:equatable/equatable.dart';

class AuthUser extends Equatable {
  final String id;
  final String? phoneNumber;
  final String? email;
  final String? displayName;
  final String? photoUrl;
  final bool isOnboarded;

  const AuthUser({
    required this.id,
    this.phoneNumber,
    this.email,
    this.displayName,
    this.photoUrl,
    this.isOnboarded = false,
  });

  AuthUser copyWith({
    String? id,
    String? phoneNumber,
    String? email,
    String? displayName,
    String? photoUrl,
    bool? isOnboarded,
  }) {
    return AuthUser(
      id: id ?? this.id,
      phoneNumber: phoneNumber ?? this.phoneNumber,
      email: email ?? this.email,
      displayName: displayName ?? this.displayName,
      photoUrl: photoUrl ?? this.photoUrl,
      isOnboarded: isOnboarded ?? this.isOnboarded,
    );
  }

  Map<String, dynamic> toMap() {
    return {
      'id': id,
      'phoneNumber': phoneNumber,
      'email': email,
      'displayName': displayName,
      'photoUrl': photoUrl,
      'isOnboarded': isOnboarded,
    };
  }

  factory AuthUser.fromMap(Map<String, dynamic> map, String docId) {
    return AuthUser(
      id: docId,
      phoneNumber: map['phoneNumber'] as String?,
      email: map['email'] as String?,
      displayName: map['displayName'] as String?,
      photoUrl: map['photoUrl'] as String?,
      isOnboarded: map['isOnboarded'] as bool? ?? false,
    );
  }

  @override
  List<Object?> get props => [id, phoneNumber, email, displayName, photoUrl, isOnboarded];
}
