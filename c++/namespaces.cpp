#include <iostream>

// los namespace son espacios fuera del main() que nos permiten definr variables con el 
// mismo nombre que las definidas en main() y luego invocarlas en main paraa utilizarlas
// es como una libreria dentro del programa  

namespace primero{

    int x = 1;

}

namespace segundo{

    int x = 2;

}

int main(){

    //int x = 0;

    //std::cout <<"sin poner de ningun espacio \n";
    //std::cout <<x <<"\n";

    // si no decimos que es de ningun espacio, tomara el valor "local" de la variable, osea
    // el valor definido en main()

    std::cout <<"poneindo del primer escpacio \n";
    std::cout <<primero::x <<"\n";

    // para decir de que espacio estamos tomando la variable ponemos el nombre del espacio
    // luego las :: y luego el nombre de la variable o funcion

    std::cout <<"poniendo del segundo espacio \n";
    std::cout <<segundo::x <<"\n";

    // otra opcion es decir antes en que espacio estamos trabajando, y asi el valor por 
    // defecto sera el de este espacio (para esto tenemos que comentar la parte donde 
    // definimos x en el main() porque sino usara esta igual)

    using namespace primero;

    std::cout <<"invocando antes el espacio \n";
    std::cout <<x <<"\n";

    // std, que usamos antes de cout o string es un namespace, lo podriamos llamar en todos
    // los programas pero al ser una libreria tan grande puede haber problemas con nombres
    // que esten en esta libreria, por esto podemos llamar funciones especificas de cada
    // namespaces

    using std::cout;

    cout <<"ahora no hace falta poner std:: antes de cada cout";



    return 0;
}










