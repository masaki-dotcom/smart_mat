<template>
  <div>    
     <!-- 固定したい部分をまとめる -->
    <div class="fixed-header">
          <div class="flex items-center ml-2 mb-2">
              <button class="bg-gray-400  text-black font-bold hover:text-white text-sm rounded px-3  ml-2" 
                  @click="$router.push('/')" >戻る</button>

              <div  class="ml-4 text-[24px] ">詳細一覧</div>        
          </div>
          
            
              <div class="flex items-center mb-2">
                  <div class="ml-4">
                    取込数 : {{ list_data.length }} 
                  </div>

                  <input class="ml-8" type="file" accept=".txt" @change="handleFileUpload" />
                  <button class="'text-xs rounded px-3 font-bold py-0.5 bg-gray-400 text-blue-700 hover:text-white " @click="sendFile" :disabled="!file">取 込</button>
              </div>
                  
              
                      <div class="flex fixed01 text-[12px]"  >                    
                          <div  class="line_top bom2 flex items-center justify-center bg-zinc-300 custom-select custom-select" @dblclick="sortColumn('productCode')">コード<span class="custom-select-arrow">{{ getSortSymbol('productCode') }}</span></div>                                               
                          <div  class="line_top bom4 flex items-center justify-center bg-zinc-300 custom-select custom-select" @dblclick="sortColumn('productTitle')">品名<span class="custom-select-arrow">{{ getSortSymbol('productTitle') }}</span></div>
                          <div  class="line_top bom6 flex items-center justify-center bg-zinc-300 custom-select custom-select" @dblclick="sortColumn('RemainingNumber')">在庫数<span class="custom-select-arrow">{{ getSortSymbol('RemainingNumber') }}</span></div>
                          <div  class="line_top bom6 flex items-center justify-center bg-zinc-300 custom-select custom-select" @dblclick="sortColumn('triggerRemainingNumber')">しきい値1<span class="custom-select-arrow">{{ getSortSymbol('triggerRemainingNumber') }}</span></div>
                          <div  class="line_top bom6 flex items-center justify-center bg-zinc-300 custom-select custom-select" @dblclick="sortColumn('tags')">しきい値2<span class="custom-select-arrow">{{ getSortSymbol('tags') }}</span></div>
                          <div  class="line_top bom1 flex items-center justify-center bg-zinc-300 custom-select custom-select" @dblclick="sortColumn('inventoryUnitPrice')">単価<span class="custom-select-arrow">{{ getSortSymbol('inventoryUnitPrice') }}</span></div>                   
                          <!-- <div  class="line_top bom3 flex items-center justify-center bg-zinc-300 custom-select custom-select" @dblclick="sortColumn('inventoryPrice')">合計金額<span class="custom-select-arrow">{{ getSortSymbol('inventoryPrice') }}</span></div>
                          <div  class="line_top bom1 flex items-center justify-center bg-zinc-300 custom-select custom-select" @dblclick="sortColumn('location')">場所<span class="custom-select-arrow">{{ getSortSymbol('location') }}</span></div>   -->
                          <div v-if="columnCount>8" class="line_top bom1 flex items-center justify-center bg-zinc-300 custom-select custom-select" @dblclick="sortColumn('登録状態')">登録状態<span class="custom-select-arrow">{{ getSortSymbol('登録状態') }}</span></div>    
                          <!-- <div v-if="columnCount>8" class="line_top bom1 flex items-center justify-center bg-zinc-300 custom-select custom-select" @dblclick="sortColumn('発注状態')">発注状態<span class="custom-select-arrow">{{ getSortSymbol('発注状態') }}</span></div>  -->
                          <div v-if="columnCount>8" class="line_top bom1 flex items-center justify-center bg-zinc-300 custom-select custom-select" @dblclick="sortColumn('購買登録日')">購買登録日<span class="custom-select-arrow">{{ getSortSymbol('購買登録日') }}</span></div> 
                          <div v-if="columnCount>8" class="line_top bom3 flex items-center justify-center bg-zinc-300 custom-select custom-select" @dblclick="sortColumn('購買発注番号')">購買発注番号<span class="custom-select-arrow">{{ getSortSymbol('購買発注番号') }}</span></div>
                          <div v-if="columnCount>8" class="line_top bom3 flex items-center justify-center bg-zinc-300 custom-select custom-select" @dblclick="sortColumn('購買発注番号2')">購買発注番号2<span class="custom-select-arrow">{{ getSortSymbol('購買発注番号2') }}</span></div>    
                          <div v-if="columnCount>8" class="line_top bom6 flex items-center justify-center bg-zinc-300 custom-select custom-select" @dblclick="sortColumn('依頼数量')">依頼数量<span class="custom-select-arrow">{{ getSortSymbol('依頼数量') }}</span></div> 
                          <!-- <div v-if="columnCount>8" class="line_top bom6 flex items-center justify-center bg-zinc-300 custom-select custom-select" @dblclick="sortColumn('数量単位')">数量単位<span class="custom-select-arrow">{{ getSortSymbol('数量単位') }}</span></div>   -->
                          <div v-if="columnCount>8" class="line_top bom1 flex items-center justify-center bg-zinc-300 custom-select custom-select" @dblclick="sortColumn('希望納期')">希望納期<span class="custom-select-arrow">{{ getSortSymbol('希望納期') }}</span></div>   
                          <div v-if="columnCount>8" class="line_top bom1 flex items-center justify-center bg-zinc-300 custom-select custom-select" @dblclick="sortColumn('納期回答')">納期回答<span class="custom-select-arrow">{{ getSortSymbol('納期回答') }}</span></div>
                          <!-- <div v-if="columnCount>8" class="line_top bom1 flex items-center justify-center bg-zinc-300 custom-select custom-select" @dblclick="sortColumn('確定取引先')">確定取引先<span class="custom-select-arrow">{{ getSortSymbol('確定取引先') }}</span></div>  -->
                          <div v-if="columnCount>8" class="line_top bom3 flex items-center justify-center bg-zinc-300 custom-select custom-select" @dblclick="sortColumn('社内連絡事項')">社内連絡事項<span class="custom-select-arrow">{{ getSortSymbol('社内連絡事項') }}</span></div>             
                               
                      </div> 
      </div>


          <!-- スクロール対象部分 -->
          <div class="work_area">
                <div v-for="list,index in list_data" :key="index" class="flex text-[12px]" >
                       
                        <div class="out_line bom2 flex items-center justify-center cursor-pointer hover:bg-slate-200 text-sm" :class="[select_index[0]===index ? 'bg-zinc-200':'']" @click="select_columns(index)">{{ list.productCode }}</div>
                        <div class="out_line bom4 flex items-center justify-center cursor-pointer hover:bg-slate-200 text-sm" :class="[select_index[0]===index ? 'bg-zinc-200':'']" @click="select_columns(index)">{{ list.productTitle }}</div>
                        <div class="out_line bom6 flex items-center justify-center cursor-pointer hover:bg-slate-200 text-sm" :class="[select_index[0]===index ? 'bg-zinc-200':'']" @click="select_columns(index)">{{ list.RemainingNumber }}</div>  
                        <!-- <div class="out_line bom6 flex items-center justify-center cursor-pointer hover:bg-slate-200 text-sm" :class="[select_index[0]===index ? 'bg-zinc-200':'']" @click="select_columns(index)">{{ list.triggerRemainingNumber }}</div> -->
                        <div class="out_line bom6 flex items-center justify-center cursor-pointer hover:bg-slate-200 text-sm"
                            :class="[select_index[0] === index ? 'bg-zinc-200' : '',list.RemainingNumber < list.triggerRemainingNumber   ? 'bg-red-300 font-bold' : '']" @click="select_columns(index)">
                            {{ list.triggerRemainingNumber }}
                        </div>
                        <!-- <div class="out_line bom6 flex items-center justify-center cursor-pointer hover:bg-slate-200 text-sm" :class="[select_index[0]===index ? 'bg-zinc-200':'']" @click="select_columns(index)">{{ list.tags }}</div> -->
                        <div class="out_line bom6 flex items-center justify-center cursor-pointer hover:bg-slate-200 text-sm"
                            :class="[select_index[0] === index ? 'bg-zinc-200' : '',list.RemainingNumber < list.tags  &&  list.tags!==0 ? 'bg-red-300 font-bold' : '']" @click="select_columns(index)">
                            {{ list.tags }}
                        </div>
                        <div class="out_line bom1 flex items-center justify-center cursor-pointer hover:bg-slate-200 text-sm" :class="[select_index[0]===index ? 'bg-zinc-200':'']" @click="select_columns(index)">{{ list.inventoryUnitPrice }}</div>                        
                        <!-- <div class="out_line bom3 flex items-center justify-center cursor-pointer hover:bg-slate-200 text-sm" :class="[select_index[0]===index ? 'bg-zinc-200':'']" @click="select_columns(index)">{{ list.inventoryPrice }}</div>
                        <div class="out_line bom1 flex items-center justify-center cursor-pointer hover:bg-slate-200 text-sm" :class="[select_index[0]===index ? 'bg-zinc-200':'']" @click="select_columns(index)">{{ list.location }}</div> -->
                        <div v-if="columnCount>8" class="out_line bom1 flex items-center justify-center cursor-pointer hover:bg-slate-200 text-sm" :class="[select_index[0]===index ? 'bg-zinc-200':'']" @click="select_columns(index)">{{ list.登録状態 }}</div>
                        <!-- <div v-if="columnCount>8" class="out_line bom1 flex items-center justify-center cursor-pointer hover:bg-slate-200 text-sm" :class="[select_index[0]===index ? 'bg-zinc-200':'']" @click="select_columns(index)">{{ list.発注状態 }}</div> -->
                        <div v-if="columnCount>8" class="out_line bom1 flex items-center justify-center cursor-pointer hover:bg-slate-200 text-sm" :class="[select_index[0]===index ? 'bg-zinc-200':'']" @click="select_columns(index)">{{ list.購買登録日 }}</div>
                        <div v-if="columnCount>8" class="out_line bom3 flex items-center justify-center cursor-pointer hover:bg-slate-200 text-sm" :class="[select_index[0]===index ? 'bg-zinc-200':'']" @click="select_columns(index)">{{ list.購買発注番号 }}</div>
                        <div v-if="columnCount>8" class="out_line bom3 flex items-center justify-center cursor-pointer hover:bg-slate-200 text-sm" :class="[select_index[0]===index ? 'bg-zinc-200':'']" @click="select_columns(index)">{{ list.購買発注番号2 }}</div>
                        <div v-if="columnCount>8" class="out_line bom6 flex items-center justify-center cursor-pointer hover:bg-slate-200 text-sm" :class="[select_index[0]===index ? 'bg-zinc-200':'']" @click="select_columns(index)">{{ list.依頼数量 }}</div>
                        <!-- <div v-if="columnCount>8" class="out_line bom6 flex items-center justify-center cursor-pointer hover:bg-slate-200 text-sm" :class="[select_index[0]===index ? 'bg-zinc-200':'']" @click="select_columns(index)">{{ list.数量単位 }}</div> -->
                        <div v-if="columnCount>8" class="out_line bom1 flex items-center justify-center cursor-pointer hover:bg-slate-200 text-sm" :class="[select_index[0]===index ? 'bg-zinc-200':'']" @click="select_columns(index)">{{ list.希望納期 }}</div>
                        <div v-if="columnCount>8" class="out_line bom1 flex items-center justify-center cursor-pointer hover:bg-slate-200 text-sm" :class="[select_index[0]===index ? 'bg-zinc-200':'']" @click="select_columns(index)">{{ list.納期回答 }}</div>
                        <!-- <div v-if="columnCount>8" class="out_line bom1 flex items-center justify-center cursor-pointer hover:bg-slate-200 text-sm" :class="[select_index[0]===index ? 'bg-zinc-200':'']" @click="select_columns(index)">{{ list.確定取引先 }}</div> -->
                        <div v-if="columnCount>8" class="out_line bom3 flex items-center justify-center cursor-pointer hover:bg-slate-200 text-sm" :class="[select_index[0]===index ? 'bg-zinc-200':'']" @click="select_columns(index)">{{ list.社内連絡事項 }}</div>


                </div>

        

      </div>
        
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
const { start, finish } = useLoading() // loading composable ローディングファイルの設定
const url_name=UrlStore() //piniaからグローバル定数を所得

//行を選択した時に色を塗りつぶす
const select_index=ref<number[]>([])
const select_columns=(index:number)=>{
  select_index.value =[index]
;}

//リストの型を指定
interface MatData {
  productCode: string
  productTitle: string
  RemainingNumber: number
  triggerRemainingNumber: number
  tags: number
  inventoryUnitPrice: number
  // inventoryPrice: number
  // location:string
  登録状態:string
  // 発注状態:string
  購買登録日:string
  購買発注番号:string
  購買発注番号2:string
  // 数量単位:string
  希望納期:string
  納期回答:string
  // 確定取引先:string
  社内連絡事項:string
  [key: string]: any //並べ変えで追加
}
const list_data = ref<MatData[]>([])
const getData =async()=>{

  try {
    start() // ローディング開始

    const iocationdata = await $fetch<MatData[]>(url_name.smart_mat_url + '最新情報所得')

    if (iocationdata) {
      list_data.value = iocationdata
    }
  } catch (error) {
    console.error('データ取得エラー:', error)
  } finally {
    finish() // ローディング終了（成功でも失敗でも必ず実行）
  }
};

// 列数を計算
const columnCount = computed(() => {
  return list_data.value.length > 0
    ? Object.keys(list_data.value[0]).length
    : 0
})

//並べ変え---------------
const sortOrders = ref<Record<string, number>>({//Record型で辞書を定義
  productCode: 1,
  productTitle: 1,
  RemainingNumber: 1,
  triggerRemainingNumber: 1,
  tags: 1,
  inventoryUnitPrice: 1,
  // inventoryPrice: 1,
  // location: 1, 
  登録状態:1, 
  // 発注状態:1,
  購買登録日:1,
  購買発注番号:1,
  購買発注番号2:1,
  // 数量単位:1,
  希望納期:1,
  納期回答:1,
  // 確定取引先:1,
  社内連絡事項:1,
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
};
//並べ変え---------------

const file = ref<File | null>(null)

const handleFileUpload = (event: Event) => {
  const target = event.target as HTMLInputElement
  if (target.files?.length) {
    file.value = target.files[0]
  }
}

const sendFile = async () => {
  if (!file.value) return

  const formData = new FormData()
  formData.append('file', file.value)
  formData.append('list_data', JSON.stringify(list_data.value))

  try {
      start() // ローディング開始
      const response = await $fetch<MatData[]>(url_name.smart_mat_url +'まなぶくんデータと結合', {
      method: 'POST',
      body: formData,
    })
    if (response) {
        list_data.value = response
    }
  } catch (error) {
    console.error('送信エラー:', error)
  } finally {
    finish() // ローディング終了（成功でも失敗でも必ず実行）
  }
};

onMounted(() => {
  getData()
  
});


</script >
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

.fixed-header {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  z-index: 20;
  background-color: white;
  margin-left: 20px;
}

/* 固定領域の高さ分、下に余白を作る */
.work_area {
  margin-top: 100px; /* fixed-header の高さに合わせて調整 */
  margin-left: 20px;
  margin-bottom: 20px;
}

.header-row {
  border-bottom: 1px solid #2b2b2b;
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
    min-width:  70px;
    width: 70px;
    padding-right: 3px;
}
</style>
