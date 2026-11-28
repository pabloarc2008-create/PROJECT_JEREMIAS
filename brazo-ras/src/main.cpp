#include <Arduino.h> 
#include <ESP32Servo.h>


// ===================================== // CONFIGURACION DE SERVOMOTORES // =====================================



Servo servos[3];

const int pines[3] = {33, 25, 26};

// Posiciones actuales 
int posiciones[3] = {90, 90, 90};

// Buffer de recepcion 
String datosRecibidos = "";
// ===================================== // VECTOR // =====================================
void procesarVector(String datos) {
  int coordenadas[3];

int primeraComa = datos.indexOf(',');
int segundaComa = datos.indexOf(',', primeraComa + 1);

// Verificar formato
if (primeraComa == -1 || segundaComa == -1) {
    Serial.println("ERROR: Formato incorrecto");
    Serial.println("Formato esperado: 90,45,120");
    return;
}

String x = datos.substring(0, primeraComa);
String y = datos.substring(primeraComa + 1, segundaComa);
String z = datos.substring(segundaComa + 1);

x.trim();
y.trim();
z.trim();

// Validar que sean numeros enteros


coordenadas[0] = x.toInt();
coordenadas[1] = y.toInt();
coordenadas[2] = z.toInt();

// Validar rango de angulos
for (int i = 0; i < 3; i++) {

    if (coordenadas[i] < 0 || coordenadas[i] > 180) {

        Serial.println("ERROR: Angulo fuera de rango");
        return;
    }
}

// Actualizar los tres servos
for (int i = 0; i < 3; i++) {

    posiciones[i] = coordenadas[i];

    servos[i].write(posiciones[i]);
}

// Confirmar posiciones
Serial.println("VECTOR RECIBIDO CORRECTAMENTE");

Serial.print("Servo 1: ");
Serial.println(posiciones[0]);

Serial.print("Servo 2: ");
Serial.println(posiciones[1]);

Serial.print("Servo 3: ");
Serial.println(posiciones[2]);

Serial.println("-----------------------------");
}



// ===================================== // SETUP // =====================================

void setup() {

Serial.begin(115200);


// Configurar servomotores
for (int i = 0; i < 3; i++) {

    servos[i].setPeriodHertz(50);

    servos[i].attach(pines[i], 500, 2400);

    servos[i].write(posiciones[i]);
}

Serial.println("=============================");
Serial.println(" CONTROL DE 3 SERVOMOTORES");
Serial.println("=============================");

Serial.println("Enviar vector:");
Serial.println("90,45,120");

}

// ===================================== // LOOP // =====================================

void loop() {

while (Serial.available() > 0) {

    char caracter = Serial.read();

    Serial.print(caracter); //Mostrar el caracter recibido en el monitor serial

    if (caracter == '\n') {

       datosRecibidos.trim();

         if (datosRecibidos.length() > 0) {

             procesarVector(datosRecibidos);
         }

         datosRecibidos = "";
     }

     else if (caracter != '\r') {

         datosRecibidos += caracter;
     }
}


}