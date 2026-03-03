import asyncio
import logging

from cbpi.api import Property, parameters
from cbpi.api.dataclasses import NotificationAction, NotificationType
from cbpi.api.step import CBPiStep


@parameters(
    [
        Property.Sensor(
            label="Chart", description="Select the sensor chart to reset"
        ),
        Property.Select(
            label="Mode",
            options=["Auto", "Prompt"],
            description="Auto: reset immediately. Prompt: ask for confirmation first.",
        ),
    ]
)
class ChartResetStep(CBPiStep):
    def __init__(self, cbpi, id, name, props, on_done):
        super().__init__(cbpi, id, name, props, on_done)
        self._logger = logging.getLogger(type(self).__name__)
        self._completed = False
        self.sensor_id = None
        self.mode = "Auto"

    async def _execute_reset_and_next(self):
        if self._completed:
            return
        self._completed = True

        if self.sensor_id is None:
            self.summary = "No chart/sensor selected"
            await self.push_update()
            await self.next()
            return

        try:
            self.cbpi.log.clear_log(str(self.sensor_id))
            self.summary = "Chart reset completed"
            await self.push_update()
        except Exception as e:
            self._logger.error("Chart reset error: %s", e)
            self.summary = "Chart reset failed"
            await self.push_update()
        finally:
            await self.next()

    async def confirm_reset(self, **kwargs):
        await self._execute_reset_and_next()

    async def cancel_reset(self, **kwargs):
        if self._completed:
            return
        self._completed = True
        self.summary = "Chart reset skipped"
        await self.push_update()
        await self.next()

    async def on_start(self):
        self.mode = self.props.get("Mode", "Auto")
        self.sensor_id = self.props.get("Chart", None)
        self.summary = ""

        if self.mode == "Auto":
            self.summary = "Starting chart reset..."
            await self.push_update()
            asyncio.create_task(self._execute_reset_and_next())
            return

        self.summary = "Waiting for confirmation"
        self.cbpi.notify(
            self.name,
            "Reset chart now? Choose Yes to reset or No to continue without reset.",
            NotificationType.INFO,
            action=[
                NotificationAction("Yes - Reset Chart", self.confirm_reset),
                NotificationAction("No - Skip Reset", self.cancel_reset),
            ],
        )
        await self.push_update()

    async def on_stop(self):
        self.summary = ""
        await self.push_update()

    async def run(self):
        while self.running:
            await asyncio.sleep(1)


def setup(cbpi):
    cbpi.plugin.register("ChartResetStep", ChartResetStep)
