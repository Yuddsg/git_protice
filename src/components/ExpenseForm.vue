<script setup lang="ts">
const description = defineModel<string>('description', { required: true })
const amount = defineModel<string>('amount', { required: true })
const expenseDate = defineModel<string>('expenseDate', { required: true })
defineProps<{ submitting: boolean }>()
const emit = defineEmits<{ submit: [] }>()
</script>

<template>
<!-- 创造账单 -->
<div class="create-expense">
  <h2>创建账单</h2>
  <form @submit.prevent="emit('submit')">
    <label>描述<input v-model="description"  required/></label>
    <label>金额<input v-model="amount"  required/></label>
    <label>日期<input v-model="expenseDate" required/></label>
    <button type="submit" :disabled="submitting">提交</button>
  </form>
</div>
</template>
