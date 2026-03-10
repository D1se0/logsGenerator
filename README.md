# LogsGenerator

LogsGenerator es una herramienta CLI en Python diseñada para generar **logs realistas de sistemas** con el objetivo de practicar **análisis de información en Linux usando Bash**.

Permite entrenar habilidades fundamentales utilizando herramientas como:

- grep
- sed
- awk
- sort
- uniq
- cut
- tr
- head / tail
- xargs

Los logs generados contienen **fragmentos ocultos de información** que deben ser reconstruidos mediante comandos de filtrado y procesamiento de texto.

Esto convierte a LogsGenerator en un **laboratorio de práctica para análisis de logs, scripting Bash y CTFs**.

---

# Características

- Generación automática de logs realistas
- Dificultades configurables
- Objetivos ocultos fragmentados
- Validación automática de soluciones
- Soporte para diferentes formatos de logs
- Escenarios simulados de ciberseguridad
- Laboratorio ideal para practicar comandos Bash

---

# Casos de uso

LogsGenerator está pensado para:

- estudiantes de ciberseguridad
- pentesters
- blue team
- administradores de sistemas
- DevOps
- personas que quieren mejorar Bash

También puede utilizarse para:

- entrenamientos tipo **CTF**
- clases de Linux
- labs de análisis de logs
- ejercicios de scripting

---

# Instalación

Clonar repositorio:

```bash
git clone https://github.com/usuario/logsGenerator.git
cd logsGenerator
```

Ejecutar:

```bash
python3 logsGenerator.py
```

No requiere dependencias externas.

---

# Uso

Generar un reto

```bash
python logsGenerator.py generate -o challenge.log -n 1000 -d hard --target FLAG
```

Parámetros:

| parámetro | descripción              |
| --------- | ------------------------ |
| -o        | archivo de salida        |
| -n        | número de líneas         |
| -d        | dificultad               |
| --target  | tipo de dato a encontrar |

---

# Tipos de target

El objetivo puede ser encontrar:

```
FLAG
IP
DOMINIO
USER
PATH
EVENT
PORT
URL
```

La información aparece fragmentada dentro de los logs.

---

# Ejemplo de fragmentos en logs

```
fragment=FLAG{
piece->linux_
token:hacker}
data_fragment=}
```

El objetivo es reconstruir:

```
FLAG{linux_hacker}
```

---

# Validar solución

```bash
python logsGenerator.py validate --file challenge.log --answer FLAG{linux_hacker}
```

La solución está codificada dentro del archivo y el script la valida automáticamente.

---

# Niveles de dificultad

## Easy

Logs simples y consistentes.

Ejemplo:

```
Jun 10 server1 sshd: Failed password from 192.168.1.23
```

## Intermediate

Se mezclan diferentes formatos:

- syslog
- apache
- nginx
- json
- custom

## Hard

Logs ofuscados con:

- espacios irregulares
- tabs
- formatos mezclados
- mayúsculas aleatorias

---

# Comandos de Linux que puedes practicar

LogForge está diseñado para practicar procesamiento de texto en Bash.

---

# grep

Buscar patrones en archivos.

Ejemplo:

```bash
grep "fragment" challenge.log
```

Expresión regular:

```bash
grep -E "fragment|token|piece" challenge.log
```

Ignorar mayúsculas:

```bash
grep -i flag challenge.log
```

---

# sed

Editor de flujo para transformar texto.

Eliminar todo antes de un patrón:

```bash
sed 's/.*fragment=//'
```

Eliminar múltiples patrones:

```bash
sed -E 's/.*(fragment=|token:|piece->)//'
```

---

# sort

Ordenar resultados.

```
sort fragments.txt
```

Eliminar duplicados:

```bash
sort -u fragments.txt
```

---

# uniq

Filtrar duplicados.

```
uniq fragments.txt
```

Contar repeticiones:

```bash
uniq -c fragments.txt
```

---

# tr

Transformar caracteres.

Eliminar saltos de línea:

```bash
tr -d '\n'
```

Convertir a minúsculas:

```bash
tr 'A-Z' 'a-z'
```

---

# cut

Extraer columnas.

```bash
cut -d ':' -f 2
```

---

# awk

Procesamiento avanzado de texto.

```bash
awk -F '=' '{print $2}'
```

---

# head y tail

Ver partes de archivos.

```
head challenge.log
tail challenge.log
```

---

# Ejemplo de análisis completo

Extraer fragmentos:

```bash
grep -E "data_fragment|piece|token|fragment" challenge.log
```

Limpiar datos:

```bash
grep -E "data_fragment|piece|token|fragment" challenge.log \
| sed -E 's/.*(data_fragment=|fragment=|token:|piece->)//'
```

Eliminar duplicados:

```bash
grep -E "data_fragment|piece|token|fragment" challenge.log \
| sed -E 's/.*(data_fragment=|fragment=|token:|piece->)//' \
| sort -u
```

Reconstruir flag:

```bash
grep -E "data_fragment|piece|token|fragment" challenge.log \
| sed -E 's/.*(data_fragment=|fragment=|token:|piece->)//' \
| tr -d '\n'
```

Resultado:

```
FLAG{linux_hacker}
```

---

# Ejemplo de laboratorio

Generar reto:

```bash
python logsGenerator.py generate -o lab.log -n 1000 -d intermediate --target FLAG
```

Encontrar fragmentos:

```bash
grep fragment lab.log
```

Reconstruir flag.

Validar resultado.

---

# Objetivo del proyecto

El objetivo de LogForge es mejorar habilidades reales en Linux:

- análisis de logs
- procesamiento de texto
- scripting Bash
- pensamiento analítico
- técnicas usadas en pentesting y blue team

---

# Futuras mejoras

- múltiples flags
- escenarios SOC
- correlación entre logs
- logs distribuidos en varios archivos
- integración con CTFs
- retos automáticos

---

# Contribuciones

Pull requests y mejoras son bienvenidas.

---

# Licencia

MIT License
