#include <iostream>
#include <vector>

// typedef y using nos permiten darle alias o nuevos nombres mas cortos a typos de variables
// que de otra manera nos tardariamos en escribir

typedef std::string text_t;
using real_t = double;

using pairlist_t = std::vector<std::pair<std::string,int>> ; // este seria un ejemplo util

int main(){

    real_t pi = 3.14159;   // es lo mismo asignar un tipo con real_t que con double
    double pe = 3.123123;

    std::cout << pi << '\n' << pe;

}

