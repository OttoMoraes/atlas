import '../../../core/network/api_client.dart';

class InsightsRepository {
  InsightsRepository(this._client) { _client.attachAuthentication(); }
  final ApiClient _client;
  Future<Map<String, dynamic>> overview() async => (await _client.dio.get<Map<String, dynamic>>('insights/overview/')).data!;
  Future<Map<String, dynamic>> exportData() async => (await _client.dio.get<Map<String, dynamic>>('privacy/export/')).data!;
}
