<template>
  <div > 
        
      <div class="flex font-bold text-5xl justify-center mt-4 ml-4" >
        <h1>Smart_Mat</h1>
      </div>
   
    <div class="flex justify-center ">
          
            <div class="py-4 mt-4 mb-4 xl:px-12" style="background-color:rgb(233, 242, 247);border-radius: 20px;border: 2px solid rgb(1, 4, 49);min-height: 750px;" >   
                    
              <div class="grid sm:grid-cols-1 md:grid-cols-1 xl:grid-cols-2 xl:gap-12 px-2 xl:px-16">
                          <button @click="$router.push('/Location_Stock_List')"
                              class="group title px-4 py-3 rounded-lg  flex justify-center text-4xl mt-8" style="min-width: 350px; width: 450px;">                    
                              <div class="title2 group-hover:text-indigo-800">
                                 仕掛かり金額 詳細                             
                            </div>
                          </button>

                       
                          <button @click="$router.push('/Location_Stock')"
                              class="group title px-4 py-3 rounded-lg  flex justify-center text-4xl mt-8" style="min-width: 350px; width: 450px;">                    
                              <div class="title2 group-hover:text-indigo-800">
                                ロケーション別 金額                             
                            </div>
                          </button>
              </div>


              <div class="grid sm:grid-cols-1 md:grid-cols-1 xl:grid-cols-2 xl:gap-12 px-2 xl:px-16">
                          <button @click="$router.push('/File_import')"
                              class="group title px-4 py-3 rounded-lg  flex justify-center text-4xl mt-8" style="min-width: 350px; width: 450px;">                    
                              <div class="title2 group-hover:text-indigo-800">
                                購買発注データ取込                             
                            </div>
                          </button>

                       
                          <button @click="$router.push('/Location_Line_Chart')"
                              class="group title px-4 py-3 rounded-lg  flex justify-center text-4xl mt-8" style="min-width: 350px; width: 450px;">                    
                              <div class="title2 group-hover:text-indigo-800">
                                仕掛かり金額の推移グラフ                            
                            </div>
                          </button>
              </div>


              <!-- <div class="grid sm:grid-cols-1 md:grid-cols-1 xl:grid-cols-2 xl:gap-12 px-2 xl:px-16">
                          <button @click="$router.push('/Config_List')"
                              class="group title px-4 py-3 rounded-lg  flex justify-center text-4xl mt-8" style="min-width: 350px; width: 450px;">                    
                              <div class="title2 group-hover:text-indigo-800">
                                S_Matデータ+発注取込                            
                            </div>
                          </button>

                       
                          <button @click="$router.push('/Location_Address')"
                              class="group title px-4 py-3 rounded-lg  flex justify-center text-4xl mt-8" style="min-width: 350px; width: 450px;">                    
                              <div class="title2 group-hover:text-indigo-800">
                                メール設定                            
                            </div>
                          </button>
              </div> -->
              
             
              <!-- <div class="grid sm:grid-cols-1 md:grid-cols-1 xl:grid-cols-2 xl:gap-12 px-2 xl:px-16">
                          <button @click="$router.push('/Config_List2')"
                              class="group title px-4 py-3 rounded-lg  flex justify-center text-4xl mt-8" style="min-width: 350px; width: 450px;">                    
                              <div class="title2 group-hover:text-indigo-800">
                                S_Matデータ+発注取込2                            
                            </div>
                          </button>

                       
                          <div>

                          </div>
              </div> -->

              <div class="grid sm:grid-cols-1 md:grid-cols-1 xl:grid-cols-2 xl:gap-12 px-2 xl:px-16">
                          <button @click="$router.push('/Config_List3')"
                              class="group title px-4 py-3 rounded-lg  flex justify-center text-4xl mt-8" style="min-width: 350px; width: 450px;">                    
                              <div class="title2 group-hover:text-indigo-800">
                                S_Matデータ+発注更新                            
                            </div>
                          </button>

                       
                          <div>

                          </div>
              </div>


              <div class="grid sm:grid-cols-1 md:grid-cols-1 xl:grid-cols-2 xl:gap-12 px-2 xl:px-16">
                          <button @click="$router.push('/Config_List4')"
                              class="group title px-4 py-3 rounded-lg  flex justify-center text-4xl mt-8" style="min-width: 350px; width: 450px;">                    
                              <div class="title2 group-hover:text-indigo-800">
                                S_Matデータ+発注更新2                            
                            </div>
                          </button>

                       
                          <div>

                          </div>
              </div>

             
             

             
        
              
              
              
                
              
              </div>
    </div>
                   
   
          
    </div>
  
</template>

<script>

</script>

<style scoped>
.title{   
    background-color: #5cb8f1;
    box-shadow: 0 2px 0 #2e83b8;
    font-weight: bold;
 
}

/* ホバー時 */
.title:hover {
  background-color: #2daeff;
  box-shadow: none;
  transform: translateY(2px); 
}
.title_s{   
    background-color: #9bacf5;
    box-shadow: 0 2px 0 #6e78a5;
    font-weight: bold;   
}

/* ホバー時 */
.title_s:hover {
  background-color: #acadb1;
  box-shadow: none;
  transform: translateY(2px); 
}
.title_y{   
    background-color: #c7d494;
    box-shadow: 0 2px 0 #92a56e;
    font-weight: bold;   
}

/* ホバー時 */
.title_y:hover {
  background-color: #a7b18c;
  box-shadow: none;
  transform: translateY(2px); 
}
.title3{   
    background-color: #9bacf5;
    box-shadow: 0 2px 0 #6e78a5;
    font-weight: bold; 
}
.title3:hover {
  background-color: #86a6b9;
  box-shadow: none;
  transform: translateY(2px); 
}
.title2{
  text-decoration: none;
  color: black;  
}

.title2:hover{
  color: rgb(29, 5, 253);  
}
</style>








