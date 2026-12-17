export  interface Expense {
  id: number;
  amount: number;
  description: string;
  expense_date: string;
  use_id:number;
}

export interface ExpenseSummary{
  expense_count: number;
  total_amount:number;
}

export type CreateExpenseInput = Omit<Expense, 'id'|'amount'> & {
  amount:string;
}

export interface DateInput{
  starter?: string | null
  endian?: string | null
  use_id:number
}

export interface ExpenseSearchResult{
  expenses:Expense[]
  summary:ExpenseSummary}

  export interface ExpenseUser{
    username:string
    password:string
  }

  export interface ExpenseLogin{
    message:string
    username:string
    use_id:number
  }