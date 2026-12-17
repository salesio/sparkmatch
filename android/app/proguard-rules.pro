# Flutter ProGuard & R8 Rules for Production Release

# Keep Flutter Engine classes
-keep class io.flutter.app.** { *; }
-keep class io.flutter.plugin.** { *; }
-keep class io.flutter.util.** { *; }
-keep class io.flutter.view.** { *; }
-keep class io.flutter.embedding.** { *; }

# Flutter Play Store Split / Deferred Components R8 Rules
-dontwarn com.google.android.play.core.**
-keep class com.google.android.play.core.** { *; }
-keep class io.flutter.embedding.engine.deferredcomponents.** { *; }

# Keep Firebase Firestore & Storage serializers
-keepattributes *Annotation*,Signature,InnerClasses,EnclosingMethod
-dontwarn com.google.firebase.**
-keep class com.google.firebase.** { *; }

# Keep Google Sign-In, Ads & Auth
-keep class com.google.android.gms.** { *; }
-dontwarn com.google.android.gms.**
-keep class com.google.ads.mediation.** { *; }
-dontwarn com.google.ads.mediation.**

# AndroidX WorkManager, Room & Startup (Fixes WorkDatabase reflection in Release builds)
-keep class androidx.work.** { *; }
-keep class androidx.room.** { *; }
-keep class androidx.startup.** { *; }
-keep class * extends androidx.room.RoomDatabase { *; }
-keep class * extends androidx.work.Worker { *; }
-keep class * extends androidx.work.ListenableWorker { *; }
-dontwarn androidx.work.**
-dontwarn androidx.room.**
-dontwarn androidx.startup.**

# Keep Gson / Json Serializers for Domain Models
-keepclassmembers class * {
    @com.google.gson.annotations.SerializedName <fields>;
}

# Preserve Line Numbers for Exception Tracebacks
-renamesourcefileattribute SourceFile
-keepattributes SourceFile,LineNumberTable
