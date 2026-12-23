<script setup lang="ts">
import { ref, onMounted, onUnmounted } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'
import { logoutExpenseUser, getUsername } from '../api/expense.ts'
import ExpenseForm from '../components/ExpenseForm.vue'
import { getExpenses, createExpense, deleteExpense, updateExpense } from '../api/expense.ts'
import type { Expense, ExpenseSearchResult } from '../types/expense.ts'
import ExpenseList from '../components/ExpenseList.vue'

const auth = useAuthStore()
const router = useRouter()
const description = ref('')
const amount = ref('')
const expenseDate = ref('')
const errorMessage = ref('')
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

async function handleSubmit(){
    submitting.value = true
    submitError.value = ''
    try{
        await createExpense({
            description: description.value,
            amount: amount.value,
            expense_date: expenseDate.value,
        })

    } catch (error) {
        submitError.value = error instanceof Error ? error.message : '创建账单失败'
    } finally {
        submitting.value = false
    }
}

async function handleRefresh() {
  showExpenses.value = true
  errorMessage.value = ''
  try
  {searchresult.value=await getExpenses({
    starter:startDate.value,
    endian:endDate.value,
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
    await deleteExpense(id)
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
    })
  }catch(error){
    submitError.value=error instanceof Error ? error.message : '失败'
  }finally
  {
    submitting.value=false
    editExpense.value=false
  }
}

function clearCreateForm() {
  description.value = ''
  amount.value = ''
  expenseDate.value = ''
}

function clearUpdateForm() {
  editExpense.value = false
  updateId.value = ''
  updateDescription.value = ''
  updateAmount.value = ''
  updateExpenseDate.value = ''
}

function clearDeleteForm() {
  deleteId.value = ''
}

function clearSearch() {
  startDate.value = null
  endDate.value = null
  searchresult.value = null
  showExpenses.value = false
  errorMessage.value = ''
}

function clearExpenseData() {
  clearCreateForm()
  clearUpdateForm()
  clearDeleteForm()
  clearSearch()
  submitting.value = false
  submitError.value = ''
}
const sessionError = ref('')
const loggingOut = ref(false)

function returnToLogin(loginMessage: string) {
  clearExpenseData()
  auth.clearUser()
  return router.replace({ name: 'login', state: { loginMessage } })
}

function handleSessionExpired() {
  returnToLogin('登录已过期，请重新登录')
}

let active = true
onMounted(async () => {
  window.addEventListener('session_expired', handleSessionExpired)
  try {
    const user = await getUsername()
    if (!active) return
    if (user) {
      auth.setUser(user.username)
    } else {
      handleSessionExpired()
    }
  } catch (error) {
    sessionError.value = error instanceof Error ? error.message : '获取当前用户失败'
  }
})

onUnmounted(() => {
  active = false
  window.removeEventListener('session_expired', handleSessionExpired)
})

async function handleLogout() {
  if (loggingOut.value) return
  loggingOut.value = true
  try {
    await logoutExpenseUser()
    if (active) await returnToLogin('退出登录成功')
  } catch (error) {
    sessionError.value = error instanceof Error ? error.message : '退出登录失败'
  } finally {
    loggingOut.value = false
  }
}
</script>

<template>
  <p v-if="sessionError">{{ sessionError }}</p>
  <template v-if="auth.isLoggedIn">
    <p>登录成功</p>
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
    <button type="button" @click="clearUpdateForm">reset清空</button>
  </form>
  <button @click="clearUpdateForm">清空</button>


 </div>

<ExpenseForm
  v-model:description="description"
  v-model:amount="amount"
  v-model:expense-date="expenseDate"
  :submitting="submitting"
  @submit="handleSubmit"
/>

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

<ExpenseList
  v-if="showExpenses"
  :searchresult="searchresult"
  :error-message="errorMessage"
  @edit="handleEdit"
/>
</main>
    <p>当前用户：{{ auth.username }}</p>
    <button type="button" :disabled="loggingOut" @click="handleLogout">
      退出登录
    </button>
  </template>
</template>
