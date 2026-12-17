import { ref } from 'vue'
import type { Expense,CreateExpenseInput,DateInput,ExpenseSearchResult,ExpenseUser,ExpenseLogin} from '../types/expense.ts'




export const expenses = ref<Expense[]>([]);
export const errorMessage = ref();

/* 读取账单数据 */
export async function getExpenses(input:DateInput):Promise<ExpenseSearchResult> {
    const response = await fetch('/api/expense/search',{
      method:'POST',
      headers:{'content-type':'application/json'},
      body:JSON.stringify(input)
      
    });
    if (!response.ok) {
      throw new Error(`查询失败(HTTP ${response.status})`);
    }
  return await response.json()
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
export async function deleteExpense(id:number,use_id:number):Promise<void>{
  const response = await fetch(`/api/expense/${id}?use_id=${use_id}`,{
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

/* 创建用户 */
export async function creatExpenseUser(input:ExpenseUser){
  const response= await fetch('/api/expense/user',{
    method:'POST',
    headers:{'content-type':'application/json'},
    body:JSON.stringify(input)
  });
    if(!response.ok){
       throw new Error(`创建失败(HTTP ${response.status})`);
    }
}

/* 登录 */
export async function loginExpenseUser(input:ExpenseUser):Promise<ExpenseLogin>{
  const response=await fetch(
    '/api/expense/user/login',
    {method:'POST',
    headers:{'content-type':'application/json'},
    body:JSON.stringify(input)
    }
  )
  if(!response.ok){
    throw new Error(`创建失败(HTTP ${response.status})`)
  }
  return  await response.json()
}