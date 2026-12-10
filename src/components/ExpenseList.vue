<script setup lang="ts">
import { ref} from 'vue'
import { getExpenses, expenses, errorMessage ,createExpense, deleteExpense,updateExpense} from '../api/expense.ts'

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

const emit = defineEmits<{
  (event: 'expense-created'): void
}>()

async function handleSubmit(){
    submitting.value = true
    submitError.value = ''
    try{
        await createExpense({
            description: description.value,
            amount: amount.value,
            expense_date: expenseDate.value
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
  await getExpenses()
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
      expense_date: updateExpenseDate.value
    })
  }catch(error){
    submitError.value=error instanceof Error ? error.message : '失败'
  }finally
  {
    submitting.value=false
  }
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
    <label>ID<input v-model="updateId" type="number" min="1" required></label>
     <label>描述<input v-model="updateDescription"  required/></label>
    <label>金额<input v-model="updateAmount"  required/></label>
    <label>日期<input v-model="updateExpenseDate" required/></label>
    <button type="submit" :disabled="submitting">提交</button>
  </form>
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
 <botton @click=handleRefresh>{{ showExpenses ? '更新账单' : '显示账单' }}</botton>
  <div class="container"  v-if="showExpenses">
<p v-if="errorMessage">{{ errorMessage }}</p>
<p v-else-if="expenses.length === 0">没有账单</p>
<ul v-else>
  <li v-for="t in expenses" :key="t.id">
    {{ t.description }} - {{ t.amount.toFixed(2) }} 
  </li>
</ul>
  </div>
</main>
</template>