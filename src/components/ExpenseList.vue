<script setup lang="ts">
import { ref} from 'vue'
import { getExpenses, expenses, errorMessage ,createExpense} from '../api/expense.ts'

const description = ref('')
const amount = ref('')
const expenseDate = ref('')
const submitError = ref('')
const submitting = ref(false)
const showExpenses = ref(false)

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


</script>




<template>
<main>
<!-- 创造账单 -->
<div class="create-expense">
  <h2>创建账单</h2>
  <form @submit.prevent="handleSubmit">
    <label>描述<input v-model="description"  required/></label>
    <label>金额<input v-model="amount"  required/></label>
    <label>日期<input v-model="expenseDate"  required/></label>
    <button type="submit" :disabled="submitting">提交</button>
    <p v-if="submitError">{{ submitError }}</p>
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