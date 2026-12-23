<script setup lang="ts">
import type { Expense, ExpenseSearchResult } from '../types/expense.ts'

defineProps<{
  searchresult: ExpenseSearchResult | null
  errorMessage: string
}>()
const emit = defineEmits<{ edit: [expense: Expense] }>()
</script>

<template>
  <div class="container">
<p v-if="errorMessage">{{ errorMessage }}</p>
<p v-else-if="searchresult?.expenses.length === 0">没有账单</p>
<ul v-else>
  <li v-for="t in searchresult?.expenses" :key="t.id">
    {{ t.description }} - {{ t.amount.toFixed(2) }} 
    <button type="button"   @click="emit('edit', t)" >编辑</button>
  </li>
</ul>
 <p>{{ searchresult?.summary.expense_count }} - {{ searchresult?.summary.total_amount.toFixed(2) }} </p>

  </div>
</template>
