//ローディング状態をグローバル管理できるようにします。
import { useState } from '#app'

export function useLoading() {
  const loading = useState<boolean>('loading', () => false)
  let startTime = 0

  function start() {
    startTime = Date.now()
    loading.value = true
  }

  async function finish() {
    const elapsed = Date.now() - startTime
    const minTime = 1000 // 最低1秒
    if (elapsed < minTime) {
      await new Promise(resolve => setTimeout(resolve, minTime - elapsed))
    }
    loading.value = false
  }

  return { loading, start, finish }
}