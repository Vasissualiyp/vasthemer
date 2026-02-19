# VasThemer

A small python package I quickly made to set colors of matplotlib plots
to be the same as colors of the terminal. Interacts well with 
[Molten-nvim](https://github.com/benlubas/molten-nvim/)!

## Usage

After installing the package, you can do:
```
from vasthemer.theming import set_theme
set_theme(<theme>, <colors_file>)
```
Where `theme` can be one of:
* `stylix`
* `stylix_transparent`
* `dark`
* `<anything else>`, which will reset to default
