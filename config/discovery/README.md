# Hardware discovery

Left builds include `central.conf` and `base.overlay`. Add `display.overlay` and the display shields only when the left half has a display.

Right builds include `discovery.conf` and `right.overlay`. Add `trackpad.overlay` and the `sweep_right_trackpad` shield only when the right half has a Cirque trackpad.

The left half reads the hardware directory from its encrypted right-half connection and exposes it to the App. The last verified inventory remains visible as offline after disconnection until the left half restarts. Older right-half firmware still sends input. To expose its trackpad in the hardware list, update the right half as well.
