1. Voltik, es una aplicacion, que te permite, cargar tu stock de baterias de autos, dar de baja cuando se realiza una venta e imprimir el stock actualizado.
2. Esta pensado para usarse en mi trabajo de venta de baterias, primeramente la idea es probarlo yo en la sucursal que trabajo, luego en las demas depende como funcione
3. Tiene que permitir, ingresar stock nuevo con llega el provedor, luego dar de baja cuando se vende una bateria y poder imprimir el stock en principio en formato excel.

4. Cada bateria bateria tiene un codigo unico, ej: 193, seguido te da la descripcion del modelo, ej: Moura M22GD modelo 12x65 60ah.
5. El negocio vende de forma minorista, es decir, un cliente, una bateria, es raro que alguien compre dos a la vez, pero podria pasar
6. Guardar el historial seria algo fundamental, por que si por error se da de baja una bateria que no se vendio, por logica el stock no va a coincidir lo que dice el sistema con lo que hay realmente, entonces buscar que baterias se dieron de baja que dia, ayuda a rastrear el error

## Table batteries

| code | description            | stock |
| ---- | ---------------------- | ----- |
| 193  | Moura M22GD 12x65 60ah | 8     |

## Table movements

| id  | code | description            | type | quantity | date        |
| --- | ---- | ---------------------- | ---- | -------- | ----------- |
| 1   | 193  | Moura M22GD 12x65 60ah | in   | 10       | 15/12 10:30 |
| 2   | 193  | Moura M22GD 12x65 60ah | sale | 1        | 20/12 16:05 |
