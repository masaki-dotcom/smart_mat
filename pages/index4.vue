<template>
  <div>
    <div class="main">
      <BokehVue :plot="plot" />
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import BokehVue from '@/components/Bokeh.vue'


//リストの型を指定
interface MatData {
  make_date: string
  stock_id: number
  deviceserialnumbers: string
  measuredAt: string
  isConnected: boolean
  productcode: string
  producttitle: string
  triggerRemainingPercent: number
  triggerRemainingNumber: number
  measurementMode: number
  measurementType: number
  inventoryUnitPrice: number
  inventoryUnitPriceCurrency: string
  inventoryPrice: number
  location: string
  location2: string
  remainingNumber: number
}

const GetData = ref<MatData[]>([])

//グラフの型を指定
interface PlotResponse {
  div: string
  script: string
}

interface Plot {
  div: string[]
  script: string[]
}

const plot = ref<Plot>({ div: [], script: [] })


const fetchPlot = async () => {
    
  const { data, error } = await useFetch<PlotResponse>(`http://localhost:5001/api/smart_mat_url/グラフ作成`, {
    method: 'POST'
  })

  
  if (error.value) {
    console.error('APIエラー:', error.value)
    return
  }

  if (data.value) {
    plot.value = {
      div: [data.value.div],         // ← string を string[] に変換
      script: [data.value.script]    // ← 同上
    }
  }
}

onMounted(async () => {
//   const { data, error } = await useFetch<MatData[]>('http://localhost:5001/api/smart_mat_url/データ所得')

//   if (data.value) {
//     GetData.value = data.value
//   }

//   console.log(GetData.value)
    fetchPlot()
})
</script>

<style scoped>
.main {
  padding-left: 15px;
}

</style>
