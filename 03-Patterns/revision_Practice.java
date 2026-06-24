public class revision_Practice {
    public static void main(String[] args) {
        int n = 5;

        // Square
        for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= n; j++) {
        System.out.print("*");
        }
        System.out.println();
        }

        // side Triangle
        for (int i = 0; i < n; i++) {
        for (int j = 0; j <= i; j++) {
        System.out.print(" * ");
        }
        System.out.println();
        }

        // Side Triangle With numbers

        for (int i = 1; i <= n; i++) {
        for (int j = 1; j <=i; j++) {
        System.out.print(j);
        }
        System.out.println();
        }

        // Side Triangle With row numbers

        for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= i; j++) {
        System.out.print(i);
        }
        System.out.println();
        }

        // // up Side down Triangle

        for (int i = n; i >0; i--) {
        for (int j = 1; j <=i; j++) {
        System.out.print(" * ");
        }
        System.out.println();
        }

        // up Side down Triangle with numbers

        for (int i = n; i >0; i--) {
        for (int j = 1; j <=i; j++) {
        System.out.print(j+" ");
        }
        System.out.println();
        }

        // Hollow rectangle

        int m = 5;
        n = 5;

        // for (int i = 1; i <= n; i++) {
        // for (int j = 1; j <=m; j++) {
        // if (i==1 || j==1 || i==n ||j ==m) {
        // System.out.print(" * ");
        // }
        // else{
        // System.out.print(" ");
        // }
        // }
        // System.out.println();
        // }

        for (int i = 0; i < n; i++) {
            // print spaces for alignment
            for (int j = 0; j < n - i - 1; j++) {
                System.out.print(" ");
            }

            // print stars (odd numbers: 1, 3, 5, 7, 9)
            for (int k = 0; k < 2 * i + 1; k++) {
                System.out.print("*");
            }
            System.out.println();
        }

    }

}
