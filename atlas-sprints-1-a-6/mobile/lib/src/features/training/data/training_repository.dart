import '../../../core/network/api_client.dart';

class TrainingRepository {
  TrainingRepository(this._client) { _client.attachAuthentication(); }
  final ApiClient _client;

  Future<List<Map<String, dynamic>>> catalog() async {
    final response = await _client.dio.get<Map<String, dynamic>>('training/catalog/');
    return (response.data!['items'] as List<dynamic>).cast<Map<String, dynamic>>();
  }

  Future<List<Map<String, dynamic>>> history() async {
    final response = await _client.dio.get<List<dynamic>>('training/sessions/');
    return response.data!.cast<Map<String, dynamic>>();
  }

  Future<Map<String, dynamic>> start(String templateKey) async {
    final response = await _client.dio.post<Map<String, dynamic>>('training/sessions/', data: {'template_key': templateKey});
    return response.data!;
  }

  Future<void> complete({required String id, required int duration, required int rpe, required String notes}) async {
    await _client.dio.patch('training/sessions/$id/', data: {'status': 'completed', 'duration_minutes': duration, 'perceived_exertion': rpe, 'notes': notes});
  }
}
