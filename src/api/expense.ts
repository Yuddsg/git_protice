import { ref } from 'vue'
import type { Expense,CreateExpenseInput } from '../types/expense.ts'



export const expenses = ref<Expense[]>([]);
export const errorMessage = ref();

/* 读取账单数据 */
export async function getExpenses() {
  try {
    const response = await fetch('/api/expense');
    if (!response.ok) {
      throw new Error(`查询失败(HTTP ${response.status})`);
    }
    const data = await response.json();
    expenses.value = data;
  } catch (error) {
    errorMessage.value = error instanceof Error ? error.message : '读取账单失败'
  }
}

/* 写入账单数据 */
export async function createExpense(input: CreateExpenseInput) : Promise<void> {
    const response = await fetch('/api/expense', {
      method: 'POST',
      headers: {'content-type': 'application/json'},
        body: JSON.stringify(input)
    });
    if (!response.ok) {
      throw new Error(`创建账单失败(HTTP ${response.status})`);
    }
}