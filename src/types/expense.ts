export  interface Expense {
  id: number;
  amount: number;
  description: string;
  expense_date: string;
}


export type CreateExpenseInput = Omit<Expense, 'id'|'amount'> & {
  amount:string;
};