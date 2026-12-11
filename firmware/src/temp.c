/* SPDX-License-Identifier: GPL-3.0-or-later */
#include <zephyr/device.h>
#include <zephyr/drivers/sensor.h>

#include "temp.h"

#if DT_HAS_COMPAT_STATUS_OKAY(nordic_nrf_temp)
static const struct device *const die = DEVICE_DT_GET_ONE(nordic_nrf_temp);
#else
static const struct device *const die;
#endif

int temp_init(void)
{
	return die && device_is_ready(die) ? 0 : -ENODEV;
}

int temp_read_c(int *celsius)
{
	struct sensor_value v;
	int err;

	if (!die || !device_is_ready(die)) {
		return -ENODEV;
	}
	err = sensor_sample_fetch(die);
	if (err) {
		return err;
	}
	err = sensor_channel_get(die, SENSOR_CHAN_DIE_TEMP, &v);
	if (err) {
		return err;
	}
	/* Round toward minus infinity so -0.5 C counts as below 0. */
	*celsius = v.val1 - (v.val1 <= 0 && v.val2 < 0 ? 1 : 0);
	return 0;
}
