import '../../../core/network/api_client.dart';

class OnboardingRepository {
  OnboardingRepository(this._client) { _client.attachAuthentication(); }
  final ApiClient _client;

  Future<void> completeProfile({required String position, required String experience, required int availability, required DateTime birthDate}) async {
    await _client.dio.patch('me/profile/', data: {'position': position, 'experience_level': experience, 'weekly_availability': availability, 'birth_date': birthDate.toIso8601String().substring(0, 10)});
  }

  Future<void> createFirstGoal({required String type, required String title, required int target}) async {
    final date = DateTime.now().add(const Duration(days: 30));
    await _client.dio.post('goals/', data: {'title': title, 'goal_type': type, 'target_value': target, 'unit': 'sessões', 'due_date': date.toIso8601String().substring(0, 10)});
  }
}
