#include <iostream>

int main(){

    int a = 20;

    std::cout <<a <<"\n";

    a = a + 1;
    a += 1;    // el += suma la canidad a la variable a
    a++;       // el operador ++ suma 1 a la variable

    std::cout <<a <<"\n";
    a = 20;

    a = a - 1;
    a -= 1;    // el operador -= resta a la variable
    a--;       // el operador -- resta 1 a la variable

    std::cout <<a <<"\n";
    a = 20;

    a = a * 2;
    a *= 2;    // *= 2 multiplica por 2 a la variable

    std::cout <<a <<"\n";
    a = 20;

    a = a / 2;
    a /= 2;    // /= 2 divide por 2 a la variable

    std::cout <<a <<"\n";
    a = 20;

    int resto = a % 3;  // el operador % nos devuelve el resto de la divicion entera

    std::cout <<resto <<"\n";

    // el orden en que hace las operaciones es de izquierda a derecha
    // parentesis primero, multiplicaciones y diviciones segundo, sumas y restas tercero



    return 0;
}