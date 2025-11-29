<template>
    <div>
         <!-- 固定したい部分をまとめる -->
            <div class="fixed-header">
                <div class="flex items-center ml-2 mb-2">
                    <button class="bg-gray-400  text-black font-bold hover:text-white text-sm rounded px-3  ml-2" 
                        @click="$router.push('/')" >戻る</button>

                    <div  class="ml-4 text-[24px] ">メール一覧</div>        
                </div>
                
                <!-- 新規・編集モードのボタン -->
                <div class="flex items-center mt-4 mb-2">
                    <!-- <input :disabled="editMode" v-model="newLocation" placeholder="ロケーション" class="border px-2 mr-2 w-48"/> -->
                    <select v-model="newLocation"  
                            :disabled="editMode"                   
                            class=" selecttBox w-48 hover:bg-zinc-300 focus:bg-white mr-2" 
                            :class="[newLocation==''? 'text-slate-400' : 'text-black' ]">
                                <option  disabled value="">選択</option>
                                <option  value="CVD">CVD</option>                                                       
                                <option  value="SP">SP</option>
                                <option  value="溝切">溝切</option>
                                <option  value="ストア">ストア</option>
                    </select>


                    <input :disabled="editMode" v-model="newAddress" placeholder="メール" class="border px-2  mr-2 w-80 selecttBox"/>
                    <input type="checkbox" v-model="newSendFlag" /> ：送信設定
                    <button v-if="! editMode" @click="addData" class="bg-blue-500 text-white px-3 ml-4 rounded">新規追加</button>
                    <!-- 編集・削除モードのボタン -->
                    <button v-if="editMode" @click="saveEdit" class="bg-green-500 text-white px-3 rounded ml-4">上書保存</button>
                    <button v-if="editMode" @click="dellData" class="bg-red-500 text-white px-3 rounded ml-2">削除</button>
                    <button v-if="editMode" @click="() => { editMode=false; editIndex=null; newLocation=''; newAddress='';newSendFlag=false }" class="bg-gray-400 text-white px-3  rounded ml-2">キャンセル</button>                   
                    
                </div>

                
                    
                    <div class="flex items-center mb-2">
                        <div class="ml-4">
                            取込数 : {{ list_data.length }} 
                        </div>
                    </div>
                        
                    
                            <div class="flex fixed01 text-[12px]"  >                    
                                <div  class="line_top bom2 flex items-center justify-center bg-zinc-300 custom-select custom-select">ロケーション</div>                                               
                                <div  class="line_top bom4 flex items-center justify-center bg-zinc-300 custom-select custom-select" >メール</div>                                
                                <div class="line_top bom3 flex items-center justify-center bg-zinc-300">送信設定</div>
                                <div  class="line_top bom1 flex items-center justify-center bg-zinc-300 custom-select custom-select">編集</div> 
                                    
                            </div> 
            </div>

            <!-- スクロール対象部分 -->
          <div class="work_area">
                <div v-for="list,index in list_data" :key="index" class="flex text-[12px] " >
                        <div class="out_line bom2 flex items-center justify-center text-sm" :class="[select_index[0]===index ? 'bg-zinc-200':'']">{{ list.location }}</div>
                        <div class="out_line bom4 flex items-center justify-center text-sm" :class="[select_index[0]===index ? 'bg-zinc-200':'']">{{ list.address }}</div>
                        <div class="out_line bom3 flex items-center justify-center text-sm" :class="[list.send_flag==true ? 'bg-blue-100':'bg-red-100']" >{{ list.send_flag==true ? '有' : '無' }}</div>
                        <div class="out_line bom1 flex items-center justify-center cursor-pointer bg-yellow-400" @click="startEdit(index); select_columns(index)">編集</div>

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
  location: string
  address: string
  send_flag: boolean  
}
const list_data = ref<MatData[]>([])
const getData =async()=>{

  try {
    start() // ローディング開始

    const iocationdata = await $fetch<MatData[]>(url_name.smart_mat_url + '各メール所得')

    if (iocationdata) {
      list_data.value = iocationdata
    }
  } catch (error) {
    console.error('データ取得エラー:', error)
  } finally {
    finish() // ローディング終了（成功でも失敗でも必ず実行）
  }
};

const newLocation = ref('')
const newAddress = ref('')
const editMode = ref(false)
const editIndex = ref<number|null>(null)
const oldLocation = ref('')
const oldAddress = ref('')
const newSendFlag = ref(false)
const oldSendFlag = ref(false)

// 追加
const addData = async () => {
    try {
        if(!newLocation.value){
            alert("ロケーションが選択されていません。")  
        }else if(! newAddress.value){
            alert("メールが設定されていません。")         
        }else{
                 // すでに同じ組み合わせが存在するかチェック
                const exists = list_data.value.some(item => 
                    item.location === newLocation.value && item.address === newAddress.value
                )
                if (exists) {
                    alert("同じロケーションとメールの組み合わせがすでに存在します。")
                    return
                }

                await $fetch(url_name.smart_mat_url + 'ロケーションメール追加', {
                    method: 'POST',
                    body: { location: newLocation.value, address: newAddress.value ,send_flag: newSendFlag.value}
                })
                getData() // 再取得
                newLocation.value = ''
                newAddress.value = ''
                newSendFlag.value=false
        }
    } catch (err) {
        console.error(err)
    }
}

// 編集
const startEdit = (index: number) => {
    editMode.value = true
    editIndex.value = index
    oldLocation.value = list_data.value[index].location   
    oldAddress.value = list_data.value[index].address
    oldSendFlag.value = list_data.value[index].send_flag
    newLocation.value = list_data.value[index].location   
    newAddress.value = list_data.value[index].address
    newSendFlag.value = list_data.value[index].send_flag
}

const saveEdit = async () => {
    if(editIndex.value===null) return
    try {
        await $fetch(url_name.smart_mat_url + 'ロケーションメール編集', {
            method: 'POST',
            body: { 
                old_location: oldLocation.value,
                old_address: oldAddress.value, 
                new_send_flag: newSendFlag.value
            }
        })        
        getData()
        editMode.value = false
        editIndex.value = null
        newLocation.value=''
        newAddress.value=''
        newSendFlag.value=false
    } catch(err) {
        console.error(err)
    }
}

//削除
const dellData=async () => {
    if(editIndex.value===null) return
    try {
        let checkSaveFlg = window.confirm('データを削除しますか?');  
        if(checkSaveFlg) { 
            await $fetch(url_name.smart_mat_url + 'ロケーションメール削除', {
                method: 'POST',
                body: { 
                    old_location: oldLocation.value,
                    old_address: oldAddress.value, 
                }
            })           
            getData()
            editMode.value = false
            editIndex.value = null
            newLocation.value=''
            newAddress.value=''
            newSendFlag.value=false
        }
    } catch(err) {
        console.error(err)
    }
}

onMounted(() => {
  getData()
  
});
</script>


<style scoped>
.selecttBox {  
  border: 1px solid #646262;    
  outline: none;
  }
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
  margin-top: 138px; /* fixed-header の高さに合わせて調整 */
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
    min-width:  50px;
    width: 50px;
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
