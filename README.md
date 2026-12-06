# Buscador CIE-10

Buscador de códigos CIE-10 en español para el personal de salud del primer nivel de atención en el Perú, sobre todo de puestos rurales y SERUMS.

- Funciona **sin internet**: es una sola página HTML que se abre con doble clic.
- Busca por **código** (`H521`, `H52.1`, `I10X`) o por **diagnóstico**, sin importar tildes ni mayúsculas.
- Muestra los códigos en **formato HIS**: sin puntos y con X en los de 3 caracteres (`I10X`).
- Copia el código con un clic.

## Uso

1. Descarga el repositorio (botón **Code → Download ZIP**) y descomprímelo.
2. Abre `index.html` en el navegador.

## Cargar la lista completa

El repositorio trae una **lista corta de ejemplo** (`data/cie10.csv`). Para usar la lista completa:

1. Prepara un CSV o Excel con dos columnas: `codigo` y `descripcion`.
2. Ejecuta:

   ```bash
   python tools/convertir.py ruta/a/tu_lista.csv
   ```

3. Vuelve a abrir `index.html`.

> **Ojo con la licencia de los datos:** antes de subir una lista completa al repositorio, revisa que su fuente permita redistribuirla. La CIE-10 es una clasificación de la OMS. Si no estás seguro, sube solo el programa y deja que cada usuario cargue su propia lista.

## Contribuir

Se aceptan *issues* y *pull requests*: reglas de codificación por programa (Salud Ocular, Daños No Transmisibles, Adulto Mayor, etc.), mejoras de búsqueda, sinónimos de uso común y correcciones.

## Aviso

Es una herramienta de apoyo. Verifica siempre el código con la normativa vigente del MINSA.

## Licencia

MIT. Ver [LICENSE](LICENSE).
