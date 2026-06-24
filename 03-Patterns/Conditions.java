
import java.util.*;

public class Conditions {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        System.out.println("Enter numbers:");
        int a=sc.nextInt();
        int b=sc.nextInt();
        System.out.println("Select operator (+,-,*,/,%)");
        String op=sc.next();
        // Odd Even
        // if(a==0){
        //     System.out.println("zero");
        // }
        // else if(a%2==0){
        //     System.out.println("Even");
        // }
        // else {
        //     System.out.println("Odd");
        // }

        // if (a==b) {
        //     System.out.println("e");
        // }
        // else if (a<b) {
        //     System.out.println("B is greater");
        // }
        // else{
        //     System.out.println("a is greater");
        // }
    
    // Calculator code

    switch (op) {
        case "+":System.out.println(a+b);
        break;
        case "-":System.out.println(a-b);
        break;
        case "*":System.out.println(a*b);
        break;
        case "/":System.out.println(a/b);
        break;
        case "%":System.out.println(a%b);
        break;
        default:
            throw new AssertionError();
    }

    
    
    
    
    }

}
