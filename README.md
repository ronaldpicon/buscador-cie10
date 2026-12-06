# Buscador CIE-10

Buscador de códigos CIE-10 en español para el personal de salud del primer nivel de atención en el Perú, sobre todo de puestos rurales y SERUMS.

- Funciona **sin internet**: es una sola página HTML que se abre con doble clic.
- Busca por **código** (`H521`, `H52.1`, `I10X`) o por **diagnóstico**, sin importar tildes ni mayúsculas.
- Muestra los códigos en **formato HIS**: sin puntos y con X en los de 3 caracteres (`I10X`).
- Copia el código con un clic.

## Uso

1. Descarga el repositorio (botón **Code → Download ZIP**) y descomprímelo.
2. Abre `index.html` en el navegador.

## Lista de códigos

El buscador trae la **lista CIE-10 completa del MINSA**: 15 037 códigos tal como vienen en el archivo `CIE10_MINSA_OFICIAL.xlsx` (hoja «VOLUMEN VIGENTE»), publicado por el MINSA en [REUNIS → Manuales y Códigos](https://www.minsa.gob.pe/reunis/?niv=1&op=3).

- `data/cie10.csv`: los 15 037 códigos y sus nombres, sin cambios salvo un resto de codificación corregido en O969.
- `data/cie10.js`: lo que carga el buscador. Muestra **14 796 códigos**: se omiten 241 categorías de 3 caracteres que el archivo repite con su forma terminada en X y el mismo nombre (por ejemplo, N10 y N10X), porque en el HIS se registra la forma con X. Si los nombres difieren (A09 y A09X), se muestran ambos.
- Las categorías de 3 caracteres que tienen subcódigos (por ejemplo, A00 → A000, A001…) aparecen marcadas: en el HIS se registra un subcódigo.

Archivo usado: SHA-256 `072fe2c4f05404281f76b661d8f4ca590a581528ae760d775347421f42d15dbe`. No se ha cotejado con los anexos de uso y cese de la RM 447-2024-MINSA: verifica siempre el código con la normativa vigente.

### Actualizar la lista

1. Descarga el Excel actualizado del MINSA, o prepara un CSV o Excel con dos columnas: `codigo` y `descripcion`.
2. Ejecuta:

   ```bash
   python tools/convertir.py CIE10_MINSA_OFICIAL.xlsx --guardar-csv
   ```

   `--guardar-csv` reemplaza también `data/cie10.csv`. Para leer Excel hace falta `pip install openpyxl`.

3. Vuelve a abrir `index.html`.

> La CIE-10 es una clasificación de la OMS; su versión en español es de la OPS. Esta lista es la que el MINSA publica para el registro HIS.

## Contribuir

Se aceptan *issues* y *pull requests*: reglas de codificación por programa (Salud Ocular, Daños No Transmisibles, Adulto Mayor, etc.), mejoras de búsqueda, sinónimos de uso común y correcciones.

## Aviso

Es una herramienta de apoyo. Verifica siempre el código con la normativa vigente del MINSA.

## Licencia

MIT. Ver [LICENSE](LICENSE).
