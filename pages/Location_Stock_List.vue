<template>
  <div>
    <div class="flex items-center mb-2 mt-2 ml-2 mb-2">
        <button class="bg-gray-400  text-black font-bold hover:text-white text-sm rounded px-3  ml-2" 
            @click="$router.push('/')" >戻る</button>

        <div  class="ml-4 text-[24px] ">{{title}} 仕掛かり金額</div>        
    </div>
    
      <div class="work_area">
        <div class="work_box1">
                  <div class="flex items-center mt-4">
                    <select
                        @change="grapfGet(selected)"
                        v-model="selected"
                        class=" ml-4 w-32 px-3 text-base font-normal text-gray-700 bg-gray-200 bg-clip-padding bg-no-repeat 
                        border border-solid border-gray-500  rounded transition ease-in-out 
                        focus:text-gray-700 focus:bg-white focus:border-blue-600 focus:outline-none"
                      >
                        <option v-for="(list, index) in options" :key="index" :value="list">
                          {{ list }}
                        </option>
                    </select>
                      <div class="flex  ml-3 butn_r">
                              <button
                                    :class="[
                                      'text-xs rounded px-3 mr-4 font-bold py-0.5',
                                      locations === 'ロケーション別'
                                        ? 'bg-blue-500 text-white'
                                        : 'bg-gray-400 text-blue-700 hover:text-white'
                                    ]"
                                    @click="selectCategory('ロケーション別')"
                                  >
                                    ロケーション別
                                </button>

                                  <!-- 班別ボタン -->
                                <button
                                    :class="[
                                      'text-xs rounded px-3 font-bold py-0.5',
                                      locations === '班別'
                                        ? 'bg-blue-500 text-white'
                                        : 'bg-gray-400 text-black hover:text-white'
                                    ]"
                                    @click="selectCategory('班別')"
                                  >
                                    班別
                                </button>
                        </div>
                </div>
                <div class="main mt-2">
                  <BokehVue :plot="plot" />
                </div>
        </div>

        <div class="work_box2 text-[12px]">
                <div class="fixed01">          
                    <div class="ml-4" v-if="list_data.length>0">{{ list_data.length  }} 件</div>              
                    <div class="flex "  >
                        <div  class="line_top bom1 flex items-center justify-center bg-zinc-300 custom-select custom-select" @dblclick="sortColumn('stock_id')">在庫ID<span class="custom-select-arrow">{{ getSortSymbol('stock_id') }}</span></div> 
                        <div  class="line_top bom2 flex items-center justify-center bg-zinc-300 custom-select custom-select" @dblclick="sortColumn('productcode')">コード<span class="custom-select-arrow">{{ getSortSymbol('productcode') }}</span></div>                                               
                        <div  class="line_top bom4 flex items-center justify-center bg-zinc-300 custom-select custom-select" @dblclick="sortColumn('producttitle')">品名<span class="custom-select-arrow">{{ getSortSymbol('producttitle') }}</span></div>
                        <div  class="line_top bom5 flex items-center justify-center bg-zinc-300 custom-select custom-select" @dblclick="sortColumn('remainingnumber')">在庫数<span class="custom-select-arrow">{{ getSortSymbol('remainingnumber') }}</span></div>
                        <div  class="line_top bom5 flex items-center justify-center bg-zinc-300 custom-select custom-select" @dblclick="sortColumn('triggerremainingnumber')">しきい値<span class="custom-select-arrow">{{ getSortSymbol('triggerremainingnumber') }}</span></div>
                        <div  class="line_top bom6 flex items-center justify-center bg-zinc-300 custom-select custom-select" @dblclick="sortColumn('location')">場所<span class="custom-select-arrow">{{ getSortSymbol('location') }}</span></div>
                        <div  class="line_top bom1 flex items-center justify-center bg-zinc-300 custom-select custom-select" @dblclick="sortColumn('location2')">班<span class="custom-select-arrow">{{ getSortSymbol('location2') }}</span></div>                   
                        <div  class="line_top bom1 flex items-center justify-center bg-zinc-300 custom-select custom-select" @dblclick="sortColumn('inventoryunitprice')">単価<span class="custom-select-arrow">{{ getSortSymbol('inventoryunitprice') }}</span></div>
                        <div  class="line_top bom1 flex items-center justify-center bg-zinc-300 custom-select custom-select" @dblclick="sortColumn('inventoryprice')">合計<span class="custom-select-arrow">{{ getSortSymbol('inventoryprice') }}</span></div>
                    </div> 
                </div>

                <div v-for="list,index in list_data" :key="index" class="flex" >
                        <div class="out_line bom1 flex items-center justify-center cursor-pointer hover:bg-slate-200 text-sm" :class="[select_index[0]===index ? 'bg-zinc-200':'']" @click="select_columns(index)">{{ list.stock_id }}</div>
                        <div class="out_line bom2 flex items-center justify-center cursor-pointer hover:bg-slate-200 text-sm" :class="[select_index[0]===index ? 'bg-zinc-200':'']" @click="select_columns(index)">{{ list.productcode }}</div>
                        <div class="out_line bom4 flex items-center justify-center cursor-pointer hover:bg-slate-200 text-sm" :class="[select_index[0]===index ? 'bg-zinc-200':'']" @click="select_columns(index)">{{ list.producttitle }}</div>
                        <div class="out_line bom5 flex items-center justify-center cursor-pointer hover:bg-slate-200 text-sm" :class="[select_index[0]===index ? 'bg-zinc-200':'']" @click="select_columns(index)">{{ formatNumber(list.remainingnumber) }}</div>
                        <div class="out_line bom5 flex items-center justify-center cursor-pointer hover:bg-slate-200 text-sm" :class="[select_index[0]===index ? 'bg-zinc-200':'']" @click="select_columns(index)">{{ list.triggerremainingnumber }}</div>
                        <div class="out_line bom6 flex items-center justify-center cursor-pointer hover:bg-slate-200 text-sm" :class="[select_index[0]===index ? 'bg-zinc-200':'']" @click="select_columns(index)">{{ list.location }}</div>
                        <div class="out_line bom1 flex items-center justify-center cursor-pointer hover:bg-slate-200 text-sm" :class="[select_index[0]===index ? 'bg-zinc-200':'']" @click="select_columns(index)">{{ list.location2 }}</div>                        
                        <div class="out_line bom1 flex items-center justify-center cursor-pointer hover:bg-slate-200 text-sm" :class="[select_index[0]===index ? 'bg-zinc-200':'']" @click="select_columns(index)">{{ formatNumber(list.inventoryunitprice) }}</div>
                        <div class="out_line bom1 flex items-center justify-center cursor-pointer hover:bg-slate-200 text-sm" :class="[select_index[0]===index ? 'bg-zinc-200':'']" @click="select_columns(index)">{{ formatNumber(list.inventoryprice) }}</div>
                </div>

        </div>

      </div>
        
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
const { start, finish } = useLoading() // loading composable ローディングファイルの設定
import BokehVue from '~/components/Bokeh.vue'
const url_name=UrlStore() //piniaからグローバル定数を所得

//行を選択した時に色を塗りつぶす
const select_index=ref<number[]>([])
const select_columns=(index:number)=>{
  select_index.value =[index]
}

const locations = ref('ロケーション別') // 初期選択は「班別」
const title = ref(locations.value)
const selected = ref('')
const options = ref<string[]>([])
//リストの型を指定
interface MatData {
  make_date: string
  stock_id: number
  deviceserialnumbers: string
  measuredAt: string
  isconnected: boolean
  productcode: string
  producttitle: string
  triggerRemainingPercent: number
  triggerremainingnumber: number
  measurementmode: number
  measurementType: number
  inventoryunitprice: number
  inventoryUnitPriceCurrency: string
  inventoryPrice: number
  location: string
  location2: string
  remainingnumber: number
  [key: string]: any //並べ変えで追加
}
const list_data = ref<MatData[]>([])

//並べ変え---------------
const sortOrders = ref<Record<string, number>>({//Record型で辞書を定義
  stock_id: 1,
  productcode: 1,
  producttitle: 1,
  remainingnumber: 1,
  triggerremainingnumber: 1,
  location: 1,
  location2: 1,
  inventoryunitprice: 1,
  inventoryprice:1,
})
const getSortSymbol = (key: string) => {
  return sortOrders.value[key] === 1 ? '▼' : '▲'
}
const sortColumn = (key: string) => {
  sortOrders.value[key] *= -1
  list_data.value.sort((a, b) => {
    const valA = a[key]
    const valB = b[key]
    if (valA < valB) return -1 * sortOrders.value[key]
    if (valA > valB) return 1 * sortOrders.value[key]
    return 0
  })
}
//並べ変え---------------

//数字を3桁表示する
const formatNumber = (value: number | string): string => {
  const num = typeof value === 'string' ? Number(value) : value;
  return isNaN(num) ? '-' : num.toLocaleString();
}

const getData =async(date: string)=>{
try {
      start() // ローディング開始
      const formData = new FormData()
      formData.append('date', date)
      const iocationdata = await $fetch<MatData[]>(url_name.smart_mat_url +'ロケーションデータ所得', {
          method: 'POST',
          body: formData,
        })

      if (iocationdata) {
        list_data.value = iocationdata
      }
  } catch (error) {
    console.error('データ取得エラー:', error)
  } finally {
    finish() // ローディング終了（成功でも失敗でも必ず実行）
  }
}


const selectCategory = (category:any) => {
  locations.value = category
  title.value = category
  //グラフの所得
  grapfGet(selected.value)
}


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

const grapfGet = async (date: string) => {
  try {
    const formData = new FormData()
    formData.append('date', date)
   
    // 型を明示する！
    const response = await $fetch<PlotResponse>(url_name.smart_mat_url +locations.value+'グラフ作成', {
      method: 'POST',
      body: formData,
    })

    plot.value = {
      div: [response.div],      // ← 正しく型付けされたので OK
      script: [response.script]
    }
    await getData(selected.value) //所得データ一覧
  } catch (error) {
    console.error('グラフ取得失敗:', error)
  }
}


const getMonthsData = async () => {
  try {
    const response = await $fetch<string[]>(url_name.smart_mat_url +'日付データ所得')
    options.value = response
    selected.value = response[0]
    
       await grapfGet(selected.value)       
  
  } catch (error) {
    console.error('日付データ取得失敗:', error)
  }
}

onMounted(() => {
  getMonthsData()
  
})
</script>
<style>
.bk-tooltip {
    min-width: 120px !important;
    max-width: 200px !important;
    white-space: nowrap;
    font-size: 12px;
}
</style>
<style scoped>
/* 並べ変え */
.custom-select {
  position: relative;
  user-select: none;
}
.custom-select-arrow {
  position: absolute;
  right: 5px;
  top: 50%;
  transform: translateY(-50%);
  pointer-events: none;
  font-size: 10px;
  color: #929292;
}
/* 並べ変え */

.fixed01{
    position: sticky;
    top: 0;
    z-index: 10;
    background-color: white;
   }
  
.main {
  padding-left: 15px;
}
.butn_r{
   height:20px ;
}
.work_area{
    display: grid;
    grid-template-columns: 750px  1fr;
    grid-template-rows: 1fr;
    
}
.work_box1{
    grid-column: 1/2;     
   
}
.work_box2{
    
    grid-column: 2/3; 
    max-height: calc(100vh - 60px); /* 上部にあるヘッダーなどの高さを差し引く */
    overflow-y: auto;
}
.out_line {
  border: 1px solid #2b2b2b;   
}
.line_top{
    border: 1px solid #2b2b2b;    
}

.out_line + .out_line ,.line_top + .line_top {
    border-left: 0;  
}
.out_line:not(:first-child),
.out_line:first-child{
    border-top: 0;
}

.bom1{
    min-width:  80px;
    width: 80px;
    padding-right: 3px;
}
.bom2{
    min-width:  140px;
    width: 140px;
    padding-right: 3px;
}
.bom3{
    min-width:  100px;
    width: 100px;
    padding-right: 3px;
}
.bom4{
    min-width:  350px;
    width: 350px;
    padding-right: 3px;
}
.bom5{
    min-width:  70px;
    width: 70px;
    padding-right: 3px;
}
.bom6{
    min-width:  160px;
    width: 160px;
    padding-right: 3px;
}
</style>
