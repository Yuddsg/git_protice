import { ref } from 'vue'
import type { Expense,CreateExpenseInput,DateInput } from '../types/expense.ts'




export const expenses = ref<Expense[]>([]);
export const errorMessage = ref();

/* 读取账单数据 */
export async function getExpenses(input:DateInput) {
  try {
    const response = await fetch('/api/expense/search',{
      method:'POST',
      headers:{'content-type':'application/json'},
      body:JSON.stringify(input)
    });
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

/* 删除账单 */
export async function deleteExpense(id:number):Promise<void>{
  const response = await fetch(`/api/expense/${id}`,{
    method: 'DELETE'
  });
  if(!response.ok){
    throw new Error(`删除账单失败(HTTP ${response.status})`);
  }
}

/* 更新账单 */
export async function updateExpense(id:number,input:CreateExpenseInput):Promise<void>{
  const response =await fetch(`/api/expense/${id}`,{
    method: 'PUT',
    headers:{'content-type':'application/json'},
    body:JSON.stringify(input)
  });
  if(!response.ok){
    throw new Error(`更新账单失败(HTTP ${response.status})`);
  }
}