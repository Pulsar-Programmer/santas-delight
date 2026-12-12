# Santa's Delight

Adds lots of new Christmas decorations into Minecraft!

## Unofficial Minecraft Java 26.4 port

Based on [FoxedDev's source](https://codeberg.org/foxeddev/santas-delight) at commit `3fde2d9`.

Install the Fabric JAR with Fabric API on both client and server. It includes all textures. For vanilla, install the data pack ZIP in the world's datapacks folder and enable the resource pack ZIP on each client. Use only one installation method.

### Build and test

With Python 3.12 in an activated virtual environment, run

```sh
python -m pip install -r requirements.txt
python package_mod.py
python smoke.py /path/to/26.4/server.jar
```

The three archives are written to `build/`. The test uses Java 25 or newer and the official 26.4 server JAR. It creates a temporary GameTest world, simulates placement of each decoration using tagged item frames, and checks for display and interaction entities. Client rendering and player interactions need in-game testing.

## Recipes

<details>
<summary>Tree Decorations</summary>
<img src="assets/recipes/tree_decorations.png" alt="Crafting grid showing a string in the top center, three gold nuggets in a horizontal line in the middle and green, yellow and red dye in the bottom row, resulting in three accordingly colored baubles.">
</details>

<details>
<summary>Wreath</summary>
<img src="assets/recipes/wreath.png" alt="Crafting grid with four spruce leaves in a ring shape and a sweetberry branch in the center resulting in a wreath.">
</details>

<details>
<summary>Garland</summary>
<img src="assets/recipes/garland.png" alt="Crafting grid with three spruce leaves in a U shape and a sweetberry branch in the center, resulting in a garland.">
</details>

<details>
<summary>String Lights</summary>
<img src="assets/recipes/lights.png" alt="Crafting grid with a string in the top center and green, red and yellow stained glass in the middle row, resulting in string lights.">
</details>

<details>
<summary>Red Stocking</summary>
<img src="assets/recipes/stocking_red.png" alt="Crafting grid with a white wool block in the center and a red wool block in the bottom right, resulting in a red stocking.">
</details>

<details>
<summary>Green Stocking</summary>
<img src="assets/recipes/stocking_green.png" alt="Crafting grid with a white wool block in the center and a green wool block in the bottom right, resulting in a green stocking.">
</details>

<details>
<summary>Gift</summary>
<img src="assets/recipes/gift.png" alt="Crafting grid with eight sheets of paper arranged in a square shape, resulting in a red gift box with a yellow ribbon.">
</details>

<details>
<summary>Candy Cane</summary>
<img src="assets/recipes/candy_cane.png" alt="Crafting grid with sugar in the top and bottom center and red dye in the middle, resulting in a candy cane.">
</details>

## Credits

This is an updated and improved version of the [Christmas Decorations for Minecraft](https://www.planetminecraft.com/data-pack/christmas-decorations-for-minecraft/) data pack by [BronGhast014](https://bronghast014.github.io/home.html).
