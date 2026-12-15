# One seat in 21,000

[Русский](README.md) · [Three diameters](docs/diameters.md#english) · [Build in Blender](docs/build.md)

## From the street / From a seat

![Left: the Palace’s proposed height compared with a person. Right: an imagined view from row 47 of the Small Hall.](images/scale-and-hall-en.jpg)

**From the street.** The proposed total height was 415 m, including a 100 m monument. Its base is therefore marked at 315 m. [Sources](docs/diameters.md#english).

**From a seat.** The view is from row 47 of an imagined 6,000-seat hall. Only the Small Hall’s proposed capacity is historical. The seating layout, lighting and finishes are invented.

![One red seat in a field of green chairs. A counting model, not a plan of the Great Hall](images/jacket-en.jpg)

**How far back can you go before you lose sight of a single seat?** Keep an eye on the red chair.

[![The rows pull apart into regular blocks of green seats](images/A2.jpg)](images/A2.jpg)

[![All 21,000 seats from above. A bright dot is still visible on the right](images/A3.jpg)](images/A3.jpg)

In 1939 the architects proposed a Great Hall for **21,000 people** at the unbuilt Palace of Soviets in Moscow. The number comes from a [published report, pp. 7 and 18](docs/diameters.md#english). The arrangement is our own counting device: 210 rows of 100 chairs, or 140 rectangular blocks of 150. This grid **does not** show the proposed amphitheatre.

**Hint.** Open the [full view](images/A3.jpg) and look just above the middle near the right edge of the field. In the scene it is row five, seat 45, counting from one.

## One room, three diameters

Three accounts agree on the number of seats. Their descriptions of the room differ by tens of metres. Iofan gave the diameter as 120 m, Gelfreikh reported 140 m in the same volume and Trukhanov wrote of about 160 m in a separate journal.

[![Three separate circles at one scale: 120, 140 and about 160 m](images/diameters.png)](docs/diameters.md#english)

[Read the evidence by page](docs/diameters.md#english) · [Check the underlying data](data/readings.json)

## Back to the scale of a hand

| [![Writing desk with lamp, telephone and typewriter](images/B1.jpg)](images/B1.jpg) | [![Brass-rimmed Cyrillic keys in close-up](images/B2.jpg)](images/B2.jpg) |
|:---|:---|
| **B1** · Writing desk | **B2** · 40 keys |

The second scene gets close enough to read the lettering. The lamp, telephone and typewriter are invented late-1930s studies, not a historical inventory. The key legends are geometry and need no external font.

## Open the model

- **To view:** download `One-in-21000.blend` under **Releases → Assets**. In Blender 4.3.2 switch between scene **A** for chairs and **B** for the desk. Press `Numpad 0` for camera view.
- **To rebuild:** [follow the three commands](docs/build.md). This checkout supplies everything needed to generate both scenes. The check compares each evaluated seat position against its expected coordinates as well as the total count.

This is a standalone study of scale. It does **not** include the architectural reconstruction, a measured floor plan, the exterior film or archival images.

[Credits and terms](CREDITS.md) · [Model geometry](src/models.py) · [Scene checks](src/check.py)
