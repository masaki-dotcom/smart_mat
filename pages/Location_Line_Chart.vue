<template>
  <div>    
    <div class="flex items-center mb-2 mt-2 ml-2 mb-2">
        <button class="bg-gray-400  text-black font-bold hover:text-white text-sm rounded px-3  ml-2" 
            @click="$router.push('/')" >戻る</button>

        <div  class="ml-4 text-[24px] "> 仕掛かり金額の推移グラフ</div>        
    </div>
    <Bokeh :plot="plot" />
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import Bokeh from '~/components/Bokeh.vue'
const { start, finish } = useLoading() // loading composable ローディングファイルの設定
const url_name=UrlStore() //piniaからグローバル定数を所得

interface Plot {
  div: string[]
  script: string[]
}

const plot = ref<Plot | null>(null)

const getData =async()=>{
  try {
    start() // ローディング開始
    const res = await $fetch<Plot>(url_name.smart_mat_url+'location_line_chart') // Flask API のURL
    plot.value = res
  } catch (error) {
    console.error('データ取得エラー:', error)
  } finally {
    finish() // ローディング終了（成功でも失敗でも必ず実行）
  }
};

onMounted(async () => {
  // const res = await $fetch<Plot>(url_name.smart_mat_url+'location_line_chart') // Flask API のURL
  // plot.value = res
  getData()
})
</script>
