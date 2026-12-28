# Raycasterで重なった部品の手前だけを選ぶ

[教材の説明と前提条件](https://seino-prince.com/book/threejs-for-creators-beginners-guide-3d-web/chapter/2b2b4ab5-d136-81eb-b98e-e4d4222e7a14/section/2b2b4ab5-d136-81fc-bbb1-c1b2d1ef9bbb)

本文に登場するコードの抜粋です。設定例や疑似コード、ほかのファイルを前提にした断片も含みます。操作対象を確認し、練習環境で必要な部分だけを試してください。

~~~~typescript
import { Raycaster, type Camera, type Object3D, type Vector2 } from 'three'

const ray = new Raycaster()

/** Return the nearest hit in the model hierarchy for a normalized point. */
export function pick(point: Vector2, camera: Camera, model: Object3D) {
  camera.updateWorldMatrix(true, false)
  model.updateWorldMatrix(true, true)
  ray.setFromCamera(point, camera)
  return ray.intersectObject(model, true)[0] ?? null
}
~~~~
