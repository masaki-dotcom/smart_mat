<template>
  <div>
    <div v-for="(item, index) in plot?.div" v-html="item" :key="index"></div>
  </div>
</template>

<script setup lang="ts">
import { watch } from 'vue'

// 正しい型（div と script は配列）
interface Plot {
  div: string[]
  script: string[]
}

// plot が null も許容する型で受け取る
const props = defineProps<{ plot: Plot | null }>()

// // スクリプトを読み込む関数
// const loadScript = (src: string, callback: () => void) => {
//   const script = document.createElement('script')
//   script.type = 'text/javascript'
//   script.charset = 'UTF-8'
//   script.src = src
//   script.onload = callback
//   document.head.appendChild(script)
// }

// // plot が更新されたらBokehスクリプトを実行
// watch(
//   () => props.plot,
//   (val) => {
//     if (!val) return // null チェック

//     loadScript('https://cdn.bokeh.org/bokeh/release/bokeh-2.2.3.min.js', () => {
//       for (const scriptText of val.script) {
//         const bokehRunScript = document.createElement('script')
//         bokehRunScript.type = 'text/javascript'
//         bokehRunScript.text = scriptText
//         document.body.appendChild(bokehRunScript)
//       }
//     })
//   },
//   { immediate: true }
// )


// Bokeh + numeral.js の読み込み
const loadScript = (src: string, callback: () => void) => {
  const script = document.createElement('script')
  script.type = 'text/javascript'
  script.src = src
  script.onload = callback
  document.head.appendChild(script)
}

watch(
  () => props.plot,
  (val) => {
    if (!val) return

    // Bokeh → numeral.js の順で読み込む
    loadScript('https://cdn.bokeh.org/bokeh/release/bokeh-2.2.3.min.js', () => {
      // ✅ numeral.js をロード
      loadScript('https://cdnjs.cloudflare.com/ajax/libs/numeral.js/2.0.6/numeral.min.js', () => {
        for (const scriptText of val.script) {
          const bokehScript = document.createElement('script')
          bokehScript.type = 'text/javascript'
          bokehScript.text = scriptText
          document.body.appendChild(bokehScript)
        }
      })
    })
  },
  { immediate: true }
)

</script>
