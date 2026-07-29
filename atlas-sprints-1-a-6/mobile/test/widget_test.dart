import 'package:flutter_test/flutter_test.dart';
import 'package:atlas_mobile/src/app.dart';

void main() {
  testWidgets('exibe a entrada do Atlas', (tester) async {
    await tester.pumpWidget(const AtlasApp());
    expect(find.text('ATLAS'), findsOneWidget);
  });
}

