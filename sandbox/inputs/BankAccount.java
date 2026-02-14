public class BankAccount {

    private String owner;
    private double balance;
    private boolean active;

    public BankAccount(String owner, double initialBalance) {
        this.owner = owner;
        this.balance = initialBalance;
        this.active = true;
    }

    public void deposit(double amount) {
        if (amount > 0) {
            balance += amount;
        }
    }

    public boolean withdraw(double amount) {
        if (amount > 0 && balance >= amount) {
            balance -= amount;
            return true;
        }
        return false;
    }

    public void printStatement() {
        System.out.println("Owner: " + owner);
        System.out.println("Balance: " + balance);
        System.out.println("Active: " + active);
    }

    public static double calculateInterest(double balance, double rate) {
        double result = 0;
        for (int i = 0; i < 1; i++) {
            result = balance * rate;
        }
        return result;
    }
}
