<script setup lang="ts">
import { ref} from 'vue'
import { getExpenses, errorMessage ,createExpense,
   deleteExpense,updateExpense,creatExpenseUser,loginExpenseUser} from '../api/expense.ts'
import type { Expense,ExpenseSearchResult} from '../types/expense.ts';

const description = ref('')
const amount = ref('')
const expenseDate = ref('')
const submitError = ref('')
const submitting = ref(false)
const showExpenses = ref(false)
const updateId = ref<number | ''>('')
const updateDescription = ref('')
const updateAmount = ref('')
const updateExpenseDate = ref('')
const deleteId = ref<number | ''>('')
const editExpense=ref<boolean>(false)
const startDate=ref(null)
const endDate=ref(null)
const searchresult=ref<ExpenseSearchResult|null>(null)
const inputUsername=ref<string>('')
const inputPassword=ref<string>('')
const loginUsername=ref<string>('')
const loginPassword=ref<string>('')
const loginmessage=ref<string>('')
const loginusername=ref<string>('')
const loginuse_id=ref<number>(0)



const emit = defineEmits<{
  (event: 'expense-created'): void
}>()

async function handleCreatUser(){
  try{
    await creatExpenseUser({
      username:inputUsername.value,
      password:inputPassword.value
    })
  }catch(error){
    errorMessage.value = error instanceof Error ? error.message : '失败'
  }
}

async function handleLogin(){
  try{
    const loginReason =  await loginExpenseUser({
      username:loginUsername.value,
      password:loginPassword.value
    })
    loginmessage.value=loginReason.message
    loginusername.value=loginReason.username
    loginuse_id.value=loginReason.use_id
  }catch(error){
    errorMessage.value = error instanceof Error ? error.message : '失败'
  }
}



async function handleSubmit(){
    submitting.value = true
    submitError.value = ''
    try{
        await createExpense({
            description: description.value,
            amount: amount.value,
            expense_date: expenseDate.value,
            use_id:loginuse_id.value
        })

        emit('expense-created')
    } catch (error) {
        submitError.value = error instanceof Error ? error.message : '创建账单失败'
    } finally {
        submitting.value = false
    }
}

async function handleRefresh() {
  showExpenses.value = true
  try
  {searchresult.value=await getExpenses({
    starter:startDate.value,
    endian:endDate.value,
    use_id:loginuse_id.value
  })
  } catch (error) {
    errorMessage.value = error instanceof Error ? error.message : '读取账单失败'
  }
}

async function handleDelete(){
  submitting.value = true
  submitError.value = ''
  try{
    const id = deleteId.value
    if (typeof id !== 'number' || !Number.isSafeInteger(id) || id <= 0) {
      throw new Error('请输入有效的账单 ID')
    }
    await deleteExpense(id,loginuse_id.value)
  }catch(error){
    submitError.value = error instanceof Error ? error.message : '删除账单失败'
  } finally{
    submitting.value = false
  }
}
/* 编辑 */
function handleEdit(edit:Expense){
  editExpense.value=true
  updateDescription.value=edit.description
  updateAmount.value=edit.amount.toFixed(2)
  updateExpenseDate.value=edit.expense_date
  updateId.value=edit.id

}

async function handleUpdate(){
  submitting.value=true
  submitError.value=''
  try{
    const id = updateId.value
    if (typeof id !== 'number' || !Number.isSafeInteger(id) || id <= 0) {
      throw new Error('请输入有效的账单 ID')
    }
    await updateExpense(id, {
      description: updateDescription.value,
      amount: updateAmount.value,
      expense_date: updateExpenseDate.value,
      use_id:loginuse_id.value
    })
  }catch(error){
    submitError.value=error instanceof Error ? error.message : '失败'
  }finally
  {
    submitting.value=false
    editExpense.value=false
  }
}

function handleClear(){
 editExpense.value=false
 submitting.value = false
 showExpenses.value = false
 updateId.value = ('')
 updateDescription.value = ('')
 updateAmount.value = ('')
 updateExpenseDate.value = ('')
 deleteId.value = ('')
}

</script>




<template>
<main>
    <p v-if="submitError">{{ submitError }}</p>
    <p v-else-if="submitting">成功</p>

<!-- 更新账单 -->
 <div>
  <h2>更新账单</h2>
  <form @submit.prevent="handleUpdate">
    <label>ID<input v-model="updateId" type="number" min="1"  :readonly="editExpense" required></label>
     <label>描述<input v-model="updateDescription"  required/></label>
    <label>金额<input v-model="updateAmount"  required/></label>
    <label>日期<input v-model="updateExpenseDate" required/></label>
    <button  :disabled="submitting">提交</button>
    <button type="reset">reset清空</button>
  </form>
  <button @click="handleClear">清空</button>


 </div>

<!-- 创造账单 -->
<div class="create-expense">
  <h2>创建账单</h2>
  <form @submit.prevent="handleSubmit">
    <label>描述<input v-model="description"  required/></label>
    <label>金额<input v-model="amount"  required/></label>
    <label>日期<input v-model="expenseDate" required/></label>
    <button type="submit" :disabled="submitting">提交</button>
  </form>
</div>

<div>
<!-- 删除账单 -->
<h2>删除账单</h2>
  <form @submit.prevent="handleDelete">
    <label>账单ID<input v-model="deleteId" type="number" min="1" required/></label>
    <button type="submit" :disabled="submitting">删除</button>
  </form>
</div>

<!-- 全部账单 -->
<h1>账单列表</h1>
<form @submit.prevent="handleRefresh">
<label>开始时间<input v-model="startDate" ></label>
<label>结束时间<input v-model="endDate" ></label>
 <button >{{ showExpenses ? '更新账单' : '显示账单' }}</button>
</form>

  <div class="container"  v-if="showExpenses">
<p v-if="errorMessage">{{ errorMessage }}</p>
<p v-else-if="searchresult?.expenses.length === 0">没有账单</p>
<ul v-else>
  <li v-for="t in searchresult?.expenses" :key="t.id">
    {{ t.description }} - {{ t.amount.toFixed(2) }} 
    <button type="button"   @click="handleEdit(t)" >编辑</button>
  </li>
</ul>
 <p>{{ searchresult?.summary.expense_count }} - {{ searchresult?.summary.total_amount.toFixed(2) }} </p>

  </div>




<!-- 创建用户 -->
<form @submit.prevent="handleCreatUser">
  <p>注册用户</p>
<label>账户：<input v-model="inputUsername" required></label>
<label>密码：<input v-model="inputPassword" required></label>
<button>提交</button>
</form>


<p>当前用户：{{ loginusername }}</p>

<!-- 登录用户 -->
 <form @submit.prevent="handleLogin">
  <p>登录用户</p>
<label>账户：<input v-model="loginUsername" required></label>
<label>密码：<input v-model="loginPassword" required></label>
<button>提交</button>
</form>
<p>{{ loginmessage }}</p>
</main>
</template>