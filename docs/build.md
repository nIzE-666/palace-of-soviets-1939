# Один файл, две сцены · One file, two scenes

[RU](../README.md) / [EN](../README.en.md) / [Данные · Evidence](../data/readings.json)

**Готовая модель.** `One-in-21000.blend` находится в релизе. Её можно смотреть без скриптов и без внешних ресурсов. Выберите сцену A или B в верхнем меню Blender. Чтобы сменить камеру, выделите A1, A2, A3, B1 или B2 в Outliner и нажмите `Ctrl+Num 0`. На ноутбуке команду можно найти через `F3` → «Сделать активной камерой» / «Set Active Object as Camera». `F12` рассчитает кадр.

**Prebuilt file.** Get `One-in-21000.blend` from Releases. No scripts or external assets are required to view it. Pick scene A or B in Blender. Select a camera by code in the Outliner and use `Ctrl+Numpad 0` or `F3` → “Set Active Object as Camera”. Press `F12` to render.

### С нуля · From source

Blender **4.3.2**, Cycles CPU. Внешние пакеты Python не нужны. Перед исполнением проверьте код. Запускайте из корня распакованного проекта, в отдельном чистом сеансе. Если Blender не в PATH, подставьте полный путь к исполняемому файлу. В PowerShell перед путём в кавычках поставьте `&`.

Use a fresh process from the root of the extracted project. Review the scripts first. No third-party Python packages are required. Replace `blender` with the full executable path if needed; prefix a quoted path with `&` in PowerShell.

```sh
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P src/build.py -- --save out/One-in-21000.blend
blender -b out/One-in-21000.blend --disable-autoexec --python-exit-code 1 -P src/check.py
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P src/build.py -- --output out/views --cameras A1,A2,A3,B1,B2 --width 2048 --samples 40
```

Первая команда собирает модель. Вторая открывает файл заново, сверяет фактические экземпляры и координаты, проверяет пять камер и отсутствие внешних данных. Третья строит сцены с нуля и считает изображения; **она не читает ваши правки из сохранённого файла**. Чтобы быстро проверить свет, замените параметры на `--cameras A1 --width 640 --samples 5`. Занятые выходные имена скрипт не перезаписывает.

The first command builds the file. The second reopens it, checks actual instances and positions, five cameras and asset independence. The last command rebuilds from source to make the five images; **it does not read your edits to the saved model**. For a test use `--cameras A1 --width 640 --samples 5`. Choose new output names for each run.

### Где лежат кресла · Where the chairs live

В узле Geometry Nodes на объекте `20 999 · Vertices` одно кресло размножается по вершинам. Мастер лежит в отдельной коллекции `Master seat` вне сцены. Красное кресло в начале координат существует отдельно; повторяющейся точки там нет. Сравнивайте число позиций, а не объектов в Outliner. Файл новой сборки может отличаться по хешу: в Blender сохраняются внутренние идентификаторы.

A Geometry Nodes modifier on the point carrier instances the unlinked master chair at 20,999 distinct vertices. The highlighted chair sits directly at the origin and the point set omits this position. Count evaluated placements, not Outliner rows. A new save has its own internal identifiers. Check [the release hash](../data/SHA256SUMS.txt) only against the downloaded original.

[Построение · Build](../src/build.py) / [Детали · Parts](../src/models.py) / [Проверка · QA](../src/check.py)
