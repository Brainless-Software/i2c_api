Class `I2CMaster` is an abstract class that represents API for talking to I2C
slaves devices from master device. This will typically be USB-I2C dongle or
possibly RaspberryPI. Library
[i2c_drivers](https://github.com/Brainless-Software/i2c_drivers) holds several
implementations of this class for various USB-I2C dongles. If you bring to your
project `i2c_drivers` library as a dependency you can create instance of
`I2CMaster` class based on configuration file. This way your code will not have
explicit dependency on any particular dongle class, and you can swap one dongle
for another without any changes to your code. To do that you can create a file
`.i2c_driver.json` at either the directory where your project is located or
under your home directory. For example to use `I2CMasterI2CDriver` from
`i2c_drivers` library create following `.i2c_driver.json`file

```json
{
  "class": "i2c_drivers.I2CMasterI2CDriver",
  "params": {
    "port": "/dev/ttyUSB0"
  }
}
```

Key `"class"` is required and its value must full class name (i.e. with module name) for a class that implements
`I2CMaster`.
Key `"params"` is in general optional but might be required for a particular
`I2CMaster` class. Each element in `"params"` corresponds to the argument in
the constructor. For example constructor for `I2CMasterI2CDriver` accepts
arguments `port` (string) and `reset` (boolean). And so they can be provided
in this json file.

Now that we have this file present we can instantiate `I2CMaster` like so

```python
from i2c_api import I2CMaster

i2c_master = I2CMaster.new_auto_instance()
```