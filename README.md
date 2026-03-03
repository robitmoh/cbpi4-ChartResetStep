# CBPi4 ChartResetStep

CraftBeerPi4 plugin that adds a mash step for resetting a chart (sensor log).

## Features

- One step resets one chart (sensor log).
- `Mode=Auto`: resets immediately and advances to the next step.
- `Mode=Prompt`: asks for confirmation and resets only after approval.

## Settings

- `Chart` (`Property.Sensor`): sensor linked to the chart you want to reset.
- `Mode` (`Property.Select`):
  - `Auto`
  - `Prompt`

## Installation (Development)

```bash
pipx runpip cbpi4 install -e /home/robit/src/cbpi4-ChartResetStep
```

## How it works

Chart data comes from CBPi log files. The step calls this for the selected sensor:

`self.cbpi.log.clear_log(str(sensor_id))`
