// File generated for project: da-match-cplp (9363680432)
// ignore_for_file: type=lint
import 'package:firebase_core/firebase_core.dart' show FirebaseOptions;
import 'package:flutter/foundation.dart'
    show defaultTargetPlatform, kIsWeb, TargetPlatform;

class DefaultFirebaseOptions {
  static FirebaseOptions get currentPlatform {
    if (kIsWeb) {
      return web;
    }
    switch (defaultTargetPlatform) {
      case TargetPlatform.android:
        return android;
      case TargetPlatform.iOS:
        return ios;
      case TargetPlatform.macOS:
        return ios;
      case TargetPlatform.windows:
        throw UnsupportedError(
          'DefaultFirebaseOptions have not been configured for windows.',
        );
      case TargetPlatform.linux:
        throw UnsupportedError(
          'DefaultFirebaseOptions have not been configured for linux.',
        );
      default:
        throw UnsupportedError(
          'DefaultFirebaseOptions are not supported for this platform.',
        );
    }
  }

  static const FirebaseOptions web = FirebaseOptions(
    apiKey: 'AIzaSyBbvanl1Z3SVMMXcGssHYeB-KfhBpnHXPM',
    appId: '1:9363680432:web:30bd2a8a9f1c0e1eff9f75',
    messagingSenderId: '9363680432',
    projectId: 'da-match-cplp',
    authDomain: 'da-match-cplp.firebaseapp.com',
    storageBucket: 'da-match-cplp.firebasestorage.app',
    measurementId: 'G-YF0NJVBV2M',
  );

  static const FirebaseOptions android = FirebaseOptions(
    apiKey: 'AIzaSyAMMobGILS4ZMlrwHufBI6eu359BSrxF04',
    appId: '1:9363680432:android:5eec2ee13a6b1762ff9f75',
    messagingSenderId: '9363680432',
    projectId: 'da-match-cplp',
    storageBucket: 'da-match-cplp.firebasestorage.app',
  );

  static const FirebaseOptions ios = FirebaseOptions(
    apiKey: 'AIzaSyBbvanl1Z3SVMMXcGssHYeB-KfhBpnHXPM',
    appId: '1:9363680432:ios:damatchcplp0000000000',
    messagingSenderId: '9363680432',
    projectId: 'da-match-cplp',
    storageBucket: 'da-match-cplp.firebasestorage.app',
    iosBundleId: 'com.damatch.app',
  );
}
