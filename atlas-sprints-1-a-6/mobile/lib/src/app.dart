import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';
import 'features/auth/presentation/auth_screen.dart';
import 'features/home/presentation/home_screen.dart';
import 'features/onboarding/presentation/onboarding_screen.dart';
import 'features/training/presentation/training_screen.dart';
import 'features/training/presentation/active_session_screen.dart';
import 'features/routine/presentation/calendar_screen.dart';
import 'features/routine/presentation/checkin_screen.dart';
import 'features/routine/presentation/notification_settings_screen.dart';
import 'features/insights/presentation/progress_screen.dart';

class AtlasApp extends StatelessWidget {
  const AtlasApp({super.key});

  @override
  Widget build(BuildContext context) => MaterialApp.router(
        title: 'Atlas',
        theme: _theme(Brightness.light),
        darkTheme: _theme(Brightness.dark),
        themeMode: ThemeMode.system,
        routerConfig: GoRouter(initialLocation: '/auth', routes: [
          GoRoute(path: '/auth', builder: (_, __) => const AuthScreen()),
          GoRoute(path: '/onboarding', builder: (_, __) => const OnboardingScreen()),
          GoRoute(path: '/home', builder: (_, __) => const HomeScreen()),
          GoRoute(path: '/training', builder: (_, __) => const TrainingScreen()),
          GoRoute(path: '/training/active', builder: (_, state) => ActiveSessionScreen(session: state.extra! as Map<String, dynamic>)),
          GoRoute(path: '/calendar', builder: (_, __) => const CalendarScreen()),
          GoRoute(path: '/check-in', builder: (_, __) => const CheckInScreen()),
          GoRoute(path: '/notification-settings', builder: (_, __) => const NotificationSettingsScreen()),
          GoRoute(path: '/progress', builder: (_, __) => const ProgressScreen()),
        ]),
      );

  ThemeData _theme(Brightness brightness) {
    final isDark = brightness == Brightness.dark;
    final scheme = ColorScheme.fromSeed(
      seedColor: const Color(0xFF126B5A),
      brightness: brightness,
      primary: isDark ? const Color(0xFF50D5B4) : const Color(0xFF126B5A),
      secondary: isDark ? const Color(0xFF8AB4FF) : const Color(0xFF1D4ED8),
      error: isDark ? const Color(0xFFFFB4AB) : const Color(0xFFB42318),
      surface: isDark ? const Color(0xFF19201D) : Colors.white,
    );
    return ThemeData(useMaterial3: true, colorScheme: scheme, scaffoldBackgroundColor: isDark ? const Color(0xFF101513) : const Color(0xFFF7F8F7), inputDecorationTheme: const InputDecorationTheme(border: OutlineInputBorder()), materialTapTargetSize: MaterialTapTargetSize.padded);
  }
}
