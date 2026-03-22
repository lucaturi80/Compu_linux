#include <iostream>

// todo el codigo de un programa en c++ funciona como una funcion principal el main(){}
// al final le ponemos un return 0, lo que hace que si el programa funciona bien debuelva
// 0 y si tiene algun error devuelve otro numero

int main(){
    // Escritura en terminal: ***********************************************************
    //  el std::cout es el standar character output se usa para escribir en la terminal
    //  el << se pone antes de lo que se quiere escribir y las cadenas de caracteres se 
    //  escriben entre "", al final de cada sentencia se pone un ;

    std::cout << "hola mundo" <<std::endl; // std::endl y \n son pasos de linea
    std::cout << "palabrerio" << '\n';

    // Tipos de variables: ***************************************************************
    //  para identificar variables primero devemos declarar de que tipo son lo que se hace
    //  poniendo el tipo al inicio de la linea, int b, declara a b como un entero, y luego
    //  asignarle un valor con el =, no hace falta asignarle un valor en la misma linea
    //  se le puede asignar luego en el programa

    // enteros (int)
    std::cout << "enteros" <<"\n";

    int a = 5;    // si a un numero con decimales le asignamos el tipo int lo truncara
    int b = 27;   // osea lo escribira sin decimales
    
    std::cout << a <<"\n" << b <<"\n";

    // reales (double)
    std::cout << "reales (double)" <<"\n";

    double c = 23.431;
    double d = 2.3213;

    std::cout << c <<"\n" << d <<"\n";

    // un solo caracter (char)
    std::cout << "un solo caracter (char)" <<"\n";

    char e = 'A';  // si ponemos varios caracteres en una variable tipo char se sobrepasara
    char f = '?';  // y solo le asignara el valor del ultimo caracter

    std::cout << e <<"\n" << f <<"\n";

    // booleano (bool)
    std::cout << "booleano, verdadero o falso (bool)" <<"\n";

    bool g = true;   // un booleano es una variable que contiene valores de verdad
    bool h = false;  // osea puede ser verdadero o falso

    std::cout << g <<"\n" << h <<"\n";

    // cadenas (string)
    std::cout << "cadena de caracteres (string)" <<"\n";

    // las cadenas de caracteres las sacamos de la libreria que pusimos al principio
    // dentro de esta libreria tenemos la sublibreria standar de donde sacamos en cout

    std::string i = "manuelina";
    std::string j = "el otro dia";

    std::cout << i <<"\n" << j <<"\n";

    // Cambio de tipo: *******************************************************************
    //  en un programa se pueden cambiar el tipo de variables de una variable

    int correctas = 8;     // con el (double) cambiamos el tipo de variable de preguntas
    int preguntas = 10;    // de int a double, si no lo hicieramos la divicion daria 0

    int puntuacion = correctas / (double) preguntas * 100;

    std::cout << "Cambio de tipo de variable:\n";
    std::cout << "su nota es: " << puntuacion <<"%\n";

    // Hacer constante una variable: *****************************************************
    //  para hacer que una variable sea 'read only', osea que no se le pueda asignar valores
    //  fuera de la inicialisacion, esto puede evitar errores mas adelante en el programa

    const double PI = 3.14159; // como convencion se ponen en mayuscula las ctes
    
    // si se intenta asignarle otro valor, el programa da error

    std::cout << "constantes \n" << PI << "\n";

    // Resivir datos de la terminal:
    
    // con cin >> podemos resivir datos de la terminal pero solo almacenara hasta un espacio
    std::string nombre;

    std::cout << "cual es tu nombre:\n";
    std::cin >> nombre;
    std::cout << nombre <<"\n";

    // si queremos leer datos que contengan espacios podemos usar la funcion getline

    std::cout << "ahora leemos el nombre compelto: \n";

    std::getline(std::cin >> std::ws, nombre);
    
    std::cout << nombre << "\n";
























    return 0;

}


