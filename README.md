### Diseño de Lenguajes de Programación
# Estructura del Escáner

El analizador léxico desarrollado adopta un diseño manual basado en máquina de estados, evitando el uso de expresiones regulares o autómatas formales. Su organización interna se divide en tres módulos fundamentales:

## Clase Token
Encarna cada unidad léxica identificada, conservando el tipo, lexema, número de línea y columna. Ofrece un formato uniforme para su visualización.

## Clase TablaSimbolos
Gestiona identificadores únicos, registrando tanto su primera ocurrencia como todas sus apariciones, y genera estadísticas de uso.

## Clase AnalizadorLexico
- **Estado interno**: Controla la posición actual, línea y columna.
- **Tablas de símbolos**: Conjuntos predefinidos para:
  - Palabras reservadas (keywords del lenguaje)
  - Operadores (aritméticos, lógicos, de asignación)
  - Delimitadores (paréntesis, llaves, punto y coma)

## Proceso de Tokenización (Etapa por Etapa)
Se inicia cargando el código fuente y ubicándose al comienzo, ejecutándose un ciclo principal mientras existan caracteres por procesar. Se omiten espacios, tabulaciones y saltos de línea; se detectan y descartan comentarios al localizar secuencias como "//" o "/* */". Luego se clasifica el carácter actual según su categoría:
- Una letra inicia un identificador o palabra reservada
- Un dígito, un número
- Una comilla, el comienzo de una cadena
- Un operador se reconoce directamente
- Un delimitador busca símbolos como "{ }", "[ ]" o "( )"

Existen funciones específicas: `verificar_identificador()`, `verificar_numero()`, y `verificar_operador()`. Cada una es invocada cuando el lector principal identifica el caso correspondiente, y se encargan de almacenar los elementos en sus listas respectivas.

## Adaptaciones para Incluir Recuperación de Errores
Gran parte de los ajustes para el manejo de errores deberían orientarse según el tipo de fallas que se desee prevenir, dado que no es factible implementar un gestor único para todos los casos. Se plantean funciones particulares que identifiquen errores por sus propias características, utilizadas luego por el lector ante discrepancias. Un ejemplo concreto sería para operadores: dado que sus posibilidades son limitadas, se podrían definir casos específicos para controlar errores, verificando el orden o combinaciones válidas.

## Código en Japonés
El uso de código en japonés añadiría complejidad. Uno de los cambios más relevantes sería no asumir que las palabras reservadas usan letras latinas, por lo que esta parte debería adaptarse. Sin embargo, si todos los símbolos reservados del lenguaje se conservan, en esencia no se requerirían modificaciones extensas. Incluso con caracteres kanji, el programa funcionaría correctamente siempre que se respeten las reglas del lenguaje, ya que la naturaleza de los caracteres no afecta el proceso mientras se siga la sintaxis definida.
