"""Constants for otodata_ble."""

DOMAIN = "otodata_ble"

# Bluetooth SIG company ID for Otodata (0x03B1).
MANUFACTURER_ID = 945

MANUFACTURER = "Otodata"

# Entry data: the monitor has sent an OTOTELE, so its name is no longer read.
CONF_SENDS_TELEMETRY = "sends_telemetry"

# Tank capacity option, in the unit of the unit_of_measurement option.
CONF_CAPACITY = "capacity"
