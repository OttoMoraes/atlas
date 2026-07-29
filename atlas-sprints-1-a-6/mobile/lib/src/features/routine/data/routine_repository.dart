import '../../../core/network/api_client.dart';

class RoutineRepository {
  RoutineRepository(this._client) { _client.attachAuthentication(); }
  final ApiClient _client;

  Future<Map<String, dynamic>> calendar() async => (await _client.dio.get<Map<String, dynamic>>('calendar/week/')).data!;

  Future<void> checkIn({required double sleepHours, required int recovery, required int pain, int? mood, String notes = ''}) async {
    final now = DateTime.now();
    final date = now.toIso8601String().substring(0, 10);
    await _client.dio.post('wellbeing/check-ins/', data: {'date': date, 'sleep_hours': sleepHours, 'recovery': recovery, 'pain': pain, 'mood': mood, 'notes': notes});
  }

  Future<Map<String, dynamic>> preferences() async => (await _client.dio.get<Map<String, dynamic>>('notifications/preferences/')).data!;
  Future<void> updatePreferences(Map<String, dynamic> values) async => _client.dio.patch('notifications/preferences/', data: values);
}
