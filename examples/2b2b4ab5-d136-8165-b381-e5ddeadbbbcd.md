# アニメーションの一時停止・再開・最初から再生を分ける

[教材の説明と前提条件](https://seino-prince.com/book/threejs-for-creators-beginners-guide-3d-web/chapter/2b2b4ab5-d136-81eb-8d52-c56d3df92e7c/section/2b2b4ab5-d136-8165-b381-e5ddeadbbbcd)

本文に登場するコードの抜粋です。設定例や疑似コード、ほかのファイルを前提にした断片も含みます。操作対象を確認し、練習環境で必要な部分だけを試してください。

~~~~typescript
import { LoopOnce, type AnimationAction } from 'three'

/** Restart an action once and keep its final pose on completion. */
export function replay(action: AnimationAction): void {
  action.reset()
  action.setLoop(LoopOnce, 1)
  action.clampWhenFinished = true
  action.play()
}
~~~~
