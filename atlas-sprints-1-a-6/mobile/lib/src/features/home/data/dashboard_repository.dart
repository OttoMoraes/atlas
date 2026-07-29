import '../../../core/network/api_client.dart';

class DashboardRepository {
  DashboardRepository(this._client) { _client.attachAuthentication(); }
  final ApiClient _client;

  Future<Map<String, dynamic>> load() async {
    final response = await _client.dio.get<Map<String, dynamic>>('insights/dashboard/');
    return response.data!;
  }
}
