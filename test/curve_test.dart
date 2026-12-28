import 'package:flutter/animation.dart';
import 'package:flutter_test/flutter_test.dart';

/// 曲線を受け取り、60論理ピクセルの移動が時間の半分でどこまで進んだかを返す。
double halfway(Curve curve) => 60 * curve.transform(0.5);

/// 三つの曲線を比較し、期待した位置関係を満たすかテストする。
void main() {
  test('同じ時間でも途中の位置が違う', () {
    expect(halfway(Curves.linear), 30);
    expect(halfway(Curves.easeIn), lessThan(30));
    expect(halfway(Curves.easeOut), greaterThan(30));
  });
}
