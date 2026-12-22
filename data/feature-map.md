# Driftwood feature map: by menu, and how to get there

**App:** Driftwood 2.0.0 (build 44), Ocean Live's launcher and companion app for the Fisker Ocean's centre screen.
**Purpose:** one list of every high-level feature, sorted by where you find it. Each feature has a stable ID.

## Contents

- [How to read this map](#how-to-read-this-map)
- [1. Getting started](#1-getting-started)
- [2. The shell](#2-the-shell)
- [3. The climate display](#3-the-climate-display)
- [4. The driver display](#4-the-driver-display)
- [5. The tabs](#5-the-tabs)
- [6. Settings](#6-settings)
- [7. Voice](#7-voice)
- [8. The copilot](#8-the-copilot)
- [9. Outside the menus](#9-outside-the-menus)
- [10. Full-screen activities](#10-full-screen-activities)
- [11. Other apps](#11-other-apps)
- [12. Driftwood hardware](#12-driftwood-hardware)
- [13. Background behaviour](#13-background-behaviour)
- [14. Developer tools](#14-developer-tools)

## How to read this map

Sections follow the order in which a driver meets things. Each table row is one feature: its stable ID, its name, what it does and what it needs. Settings paths are written *Settings → Group → Item*. "See" points to the row or section that explains the same thing in full.

The **Needs** column lists tags separated by commas. "A or B" means either one is enough. A note in brackets limits a tag to one part of the feature: "Park (typing)" means only typing waits for Park.

### Where it works

| Tag | Meaning |
|---|---|
| Car | The car's centre screen (the head unit). |
| Any | Any Android device, including an emulator. |
| HW | Needs Driftwood hardware (Harbor, Flare, Quasar or Buoy). |
| Dev | Shown only when *Settings → About → Developer options* is on. |

### What else it needs

| Tag | Meaning |
|---|---|
| Park | Waits until the car is in Park. If the gear is unknown, Driftwood treats the car as moving. |
| Bridge | Needs the vehicle-data bridge on the head unit (port 8899). |
| Sign-in | Needs a free Ocean Live account. |
| Net | Needs an internet connection. |
| OBD | Needs a Bluetooth OBD adapter. |
| Cam | Needs a camera on the device. |

---

## 1. Getting started

| ID | Feature | What it does | Needs |
|---|---|---|---|
| GS-01 | Install | Installs Driftwood from Ocean Live's small USB key. Its Setup app downloads the newest Driftwood, checks that Ocean Live signed it, and hands it to Android's install screen. | Car, Park, Net |
| GS-02 | First-start tour | Runs a 10-step tour: welcome, driving side, set-up, floating Back and Home buttons, home screen and driving, music access, a voice for map apps, climate strip, dock position, done. Steps with a check show "On" or "Not yet" and a "Do it for me" button. Replay it from Settings → About → Show the tour again (SET-31). | Car |
| GS-03 | What needs Park | Lets every Driftwood tab be opened and read while driving, along with CoastPlay, NewPipe audio, voice and the copilot, and with every installed app that is not a video app, game, photo viewer or browser (APPS-02). Makes individual actions wait for Park: video apps, games, photo viewers, browsers, typing a destination, Store installs, copilot sign-in, file pickers and start-of-drive automations. A feature's Needs column (SH-38, WATCH-02, CAR-04, CLIM-03) says when it waits. | Car |
| GS-04 | Where Driftwood runs | Runs as the full app on the car. On Driftwood hardware it drives that box. On any other Android device the dock offers only Home, Media, Battery, Apps and Settings; each feature keeps the needs listed in its own row. | Any |

## 2. The shell

The shell is what appears on every screen.

### 2.1 Top bar

| ID | Feature | What it does | Needs |
|---|---|---|---|
| SH-01 | Connection dot | Pulses when Driftwood is connected to the car and turns amber when it is not. | Any |
| SH-02 | Car-data chip | Shows the car-data state: "Car connected", "Reading the car", "Demo car" or "Car asleep". | Any |
| SH-03 | 12 V chip | Shows the 12 V battery's grade (see BATT-04); tap it for details. | Car, Bridge or OBD |
| SH-04 | Mic button | Appears when voice is on, unless the floating mic (SH-41) is showing. | Any |
| SH-05 | Driver button | Switches the driver profile at any time. | Any |
| SH-06 | Message bar | Slides short messages in at the top for a couple of seconds. | Any |

### 2.2 Dock

| ID | Feature | What it does | Needs |
|---|---|---|---|
| SH-10 | Dock and rail | Shows a bar across the bottom when the screen is upright, or an icon-only rail on the left when it is sideways. | Any |
| SH-11 | Five spaces | Groups the tabs into five spaces: Home · Drive (Navigate, Route, Charge) · Media (Media, Watch) · Car (Car, Battery, Climate, Status, Road) · Apps (Apps, Store, Settings). Each space remembers its last tab. | Any |
| SH-12 | Hide tabs | Hides tabs from the dock in Settings → Dock tabs (SET-20). Home and Settings cannot be hidden. | Any |
| SH-13 | Dock position | Slides the dock so it sits just above the climate buttons. Set it in Settings → Dock position (SET-19). | Car |
| SH-14 | Driving side | Moves the dock, floating buttons and climate controls for left- or right-hand drive. Set it in Settings → Driving side (SET-18). | Any |

### 2.3 Dock shortcut strip

| ID | Feature | What it does | Needs |
|---|---|---|---|
| SH-20 | Shortcut strip | Holds Climate, AUTO, Defrost and up to four shortcuts of your choice. On the car it sits on the climate display while Driftwood's climate strip is showing; otherwise at the foot of the dock. | Any |
| SH-21 | Choose shortcuts | Lets you choose the shortcuts in Settings → Dock shortcuts (SET-21), or by long-pressing the strip in Park. Choices: Climate AUTO, FiPilot speed warning, Driver display directions, Day or night, Do not disturb, Dashcam, Fisker's screen, Surround view, 3D view, Left camera, Right camera, Settings, a favourite app. While driving, a favourite app that waits for Park shows "<App>: video, games and browsers open in Park". | Any |
| SH-22 | Fisker-backed shortcuts | Offers AUTO, FiPilot, the camera views and Fisker's screen only while Fisker's app is on the car. | Car |
| SH-23 | Camera-view shortcuts | Opens Fisker's own surround or 3D view by pressing Fisker's button in Park. Left camera and Right camera ask the car for its side camera view through the vehicle-data bridge, only with a tap under 10 s old, in Park (confirmed by the car's gear signal and the head unit), standing still (under 0.5 km/h), Demo off and while no software update is being installed (BG-18); a refusal names its reason ("Left camera didn't open (refused: …)"). While a side view is showing, the same shortcut closes it in any gear, and the view also closes by itself when the car leaves Park or goes above 16 km/h (BG-19). | Car, Park (opening), Bridge (left and right camera) |
| SH-24 | Strip on the dock too | Also shows the shortcut strip at the foot of the dock on the car, when "Climate strip on the dock too" is on in Settings → Dock shortcuts (SET-21). | Any |

### 2.4 Quick settings

Pull down from the top edge of the screen.

| ID | Feature | What it does | Needs |
|---|---|---|---|
| SH-30 | Quick settings sheet | Shows the clock, outside temperature, charge and 12 V at the top, with tiles below. Drag up, tap outside or press Back to close it. | Any |
| SH-31 | Wi-Fi and Bluetooth | Turns Wi-Fi and Bluetooth on; a second tap turns them off. Hold a tile for more options. | Any |
| SH-32 | Day or night, volume, brightness | Switches between day and night with a toggle, and sets volume and brightness with sliders. | Any |
| SH-33 | Do not disturb | Turns Do not disturb on or off. | Any |
| SH-34 | Car data tile | Opens Settings → Car data (SET-02). | Any |
| SH-35 | Driver display directions | Turns next-turn directions on the driver display (DD-04) on or off. | Car |
| SH-36 | Climate bar | Swaps between Driftwood's climate strip (CS-01) and Fisker's; hold the tile for both choices. Until you choose, Driftwood's strip shows only while the bridge answers. | Car, Bridge |
| SH-37 | Settings, Home, Send to car | Opens Settings, Home or Send to car (FA-03). | Any |
| SH-38 | Stop charging | Stops a charge in progress. The tile appears when Driftwood judges the car to be charging, from the charge-cable code or the charge-plug lamp. | Car, Park, Bridge |
| SH-39 | Over other apps | Lets you pull the sheet down over maps and music, and show short notes. Not over CoastPlay or AutoKit: they keep every touch, and the pill at the top edge is not drawn over them. Set it in Settings → Quick settings (SET-17). | Any |

### 2.5 Floating buttons

| ID | Feature | What it does | Needs |
|---|---|---|---|
| SH-40 | Back and Home | Goes back, or opens Driftwood, on a tap; opens Fisker's own screen on a hold (see IN-01). Drag a button to move it; its spot is remembered. A tap on Back or Home also cancels an AutoKit come-back that is still waiting (BG-15). | Car |
| SH-41 | Mic | Appears while voice is on. Tap it to talk; hold it to open Settings. | Car |
| SH-42 | Swap | Switches between Driftwood and CoastPlay (INT-01). Appears while CoastPlay is installed. | Car |
| SH-43 | "Driftwood back button" | Runs the floating buttons as an Android accessibility service. Switch it on from the tour (GS-02) or in Android's Accessibility settings. The same service brings AutoKit back when the car's own screens hide it (BG-15), holds the car's keys over AutoKit (BTN-07) and lends its window access to camping mode's chip and dark screen (SH-57, SH-58), so they all need it on. | Car |

### 2.6 Cards and prompts that appear on their own

| ID | Feature | What it does | Needs |
|---|---|---|---|
| SH-50 | "Who's driving?" | Asks who is driving when Driftwood starts or the car wakes, if there is more than one driver. | Car |
| SH-51 | Update progress card | Shows update progress in a floating card over every tab: downloading, checking, waiting for Park, installing, done. | Any |
| SH-52 | 12 V alert | Shows a message and highlights the 12 V card on Home (HOME-04) when the 12 V grade gets worse. | Car |
| SH-53 | Home hint | Shows a small hint to make Driftwood the home screen. | Car |
| SH-54 | Safe-start notice | Shows "Driftwood restarted after repeated crashes – some features paused". | Any |
| SH-55 | Voice panel | Shows the listening panel and its replies (see section 7). | Any |
| SH-56 | Built-in guide | Opens the Driftwood guide, with a button for every tab, setting and action. Open it from Settings → Help (SET-00) or by saying "help". | Any |
| SH-57 | Camping mode status chip | While camping mode runs (SET-36), a small chip at the top of every screen shows "Camping · <time on> · used <N>% · <battery>%" with an Off button, plus a warning line when a part needs attention; after the mode ends, the same chip shows "Camping mode ended: <reason>. …" with an OK button until the car leaves Park. | Car, Park |
| SH-58 | Camping mode dark screen | With camping mode's Screen off option on, the centre screen goes black at its lowest backlight after 30 seconds of camping mode in Park; a touch (or a warning) wakes it for 30 seconds. | Car, Park |
| SH-59 | May the 4th intro card | Covers the screen once a year on May 4, in Park, while the Galaxy theme (SET-37) is on: "A long time ago, in a car not so far away…", "DRIFTWOOD", "Happy May the 4th." with "Let's go" (keeps the Galaxy) and "Back to my theme" (turns it off for the day). | Any, Park (to show) |

## 3. The climate display

The climate display is the car's second screen.

| ID | Feature | What it does | Needs |
|---|---|---|---|
| CS-01 | Driftwood's climate strip | Shows Driftwood's own strip over Fisker's on the climate display, with three pages (Climate, Heat, Air) that you swipe left and right; in the Galaxy theme it has a light-blue rim. Swap to Fisker's strip from quick settings (SH-36). Switch it off in Settings → Driftwood while driving (SET-04). | Car, Bridge |
| CS-02 | Minus and plus zones | Splits each button into zones: tap its left or right end for one step down or up, with no swipe. On each page, one Climate button opens the Climate tab. | Car |
| CS-03 | Climate buttons | Controls A/C, MAX A/C, front and rear defrost, passenger link and unlink, recirculation, mute, wheel heat, seat heat levels and airflow. | Car, Bridge |
| CS-04 | Fan | Sets the fan speed: minus for slower, plus for faster. At the lowest speed, minus switches the climate off and plus switches it on. | Car, Bridge |
| CS-05 | Temperature | Sets the driver and passenger temperature: minus for cooler, plus for warmer. | Car, Bridge |
| CS-06 | Volume and speakers | Sets the volume: minus for quieter, plus for louder. Tap the speaker to switch the speakers off; tap it again to restore them. | Car, Bridge |
| CS-07 | Readings and notes | Reads values back from the car, holds them briefly after a change, and explains them in a small note ("Fan off. Tap plus to turn it on"). Shows "Busy, tap again" when two changes are still running. | Car |
| CS-08 | Rest while the screen is off | Stops reading from the car while the screen is off. | Car |
| CS-09 | Shortcuts on the climate display | Puts AUTO and your shortcuts (SH-20 to SH-24) on the climate display next to the climate pages. | Car |

## 4. The driver display

| ID | Feature | What it does | Needs |
|---|---|---|---|
| DD-01 | Show Driftwood on the driver display | Puts Driftwood's own instrument display on another screen. Off by default unless Driftwood hardware is present. Set it in Settings → Driver display (SET-03). | Any |
| DD-02 | Which screen | Picks the screen automatically, or offers one button per connected display. | Any |
| DD-03 | Gauges and telltales | Shows speed, gear, charge and range, power and regen, trip meter, warning lights and turn signals, with a light bar under the speed that follows the look (a blue blade in the Galaxy theme). | Any |
| DD-04 | Next-turn directions | Shows the turn icon, distance and road, fed by Driftwood's Navigate tab (NAV-04) or by Google Maps and Waze (INT-02). | Any |
| DD-05 | Cruise line and driver assist | Shows the car's cruise gap and the vehicle ahead. | Car, Bridge |
| DD-06 | Charging and park panels | Shows different panels while charging and while parked. | Any |
| DD-07 | Rear camera | Shows the rear camera in Reverse. | Cam |
| DD-08 | Dog Mode card | Replaces the gauges while Dog Mode (FA-01) is on. | Car |
| DD-09 | Units and warning lights | Shows miles or kilometres, and lets you switch off individual warning lights (safety lights stay on). | Any |

## 5. The tabs

### 5.1 Home

| ID | Feature | What it does | Needs |
|---|---|---|---|
| HOME-01 | Clock, date and gear | Shows the clock, the date, and P R N D with the current gear lit, plus a status line such as "Ready · parked". | Any |
| HOME-02 | Battery ring | Shows charge % and range; turns green while charging; shows "≈" when the range is estimated. | Any |
| HOME-03 | 3D car | Shows the car in 3D: drag to turn it, tap to open the Battery tab. Its windows follow the car's. | Any |
| HOME-04 | 12 V card | Appears when the 12 V battery is a bit low or worse. | Car |
| HOME-05 | Copilot card | Shows your last copilot question and answer for about 45 seconds. | Sign-in, Net |
| HOME-06 | Navigate card | Shows a live map around the car; tap it to open a navigation app. | Any |
| HOME-07 | Now playing | Shows the title, artist, art and play controls. | Any |
| HOME-08 | Road card (optional) | Shows a small Road view (ROAD-01) on Home, with a short status at the top right such as "No vehicles reported" or "Roadside only". Set it in Settings → Road view (SET-16). | Car, Bridge |
| HOME-09 | Quick tiles | Shows up to four tiles under the battery card, chosen by what is relevant at the time (seen: Climate, Charge, Apps, Battery, Media, and one that leads to "Save Home in Drive"). | Any |

### 5.2 Media

| ID | Feature | What it does | Needs |
|---|---|---|---|
| MEDIA-01 | Now playing controls | Shows large Previous, Play/Pause and Next buttons that control whatever app is playing. | Any |
| MEDIA-02 | App or Bluetooth source | Picks the source: an app, or a paired phone, with Connect, Disconnect and Pair a new phone. | Any |
| MEDIA-03 | Karaoke | Shows the song's words in time with the music, from LRCLIB. | Net |
| MEDIA-04 | Music app chips | Opens installed music apps such as Spotify, YouTube Music, Pandora, Pocket Casts and TuneIn. | Any |

### 5.3 Watch

| ID | Feature | What it does | Needs |
|---|---|---|---|
| WATCH-01 | Video apps | Lists YouTube (NewPipe, LibreTube) and Twitch (Xtra) apps. Each row has Install, Get Firefox or Open. | Any |
| WATCH-02 | Prime Video | Opens Amazon's site full screen in Driftwood's own player (see FA-02) or in Firefox. Plays in Park only. | Car, Park, Net |
| WATCH-03 | Streaming in Firefox | Opens Netflix, Disney+, Max, Pluto TV and Tubi in Firefox. | Net |
| WATCH-04 | Your own videos | Lists Jellyfin, VLC and mpv. | Any |
| WATCH-05 | AI box card | Shows an AI box's screen over USB or Wi-Fi (see FA-05), with an AutoKit button if AutoKit is installed. | Any |

### 5.4 Car

| ID | Feature | What it does | Needs |
|---|---|---|---|
| CAR-01 | Health headline | Sums up the car's health in one line, such as "Everything looks good", "12 V battery is low" or "A tire is low". | Any |
| CAR-02 | 3D car with hotspots | Shows turning rings on each wheel; tap a hotspot for that part. | Any |
| CAR-03 | Windows and doors card | Shows the state of each window and door. | Car, Bridge |
| CAR-04 | Steering wheel card (new) | Starts steering-column adjustment with "Adjust"; move the column with the left scroll wheel on the steering wheel, then tap "Done". Adjustment ends by itself after 60 s or when the car leaves Park. Marked "Not yet tested in the car". | Car, Park, Bridge |
| CAR-05 | Health list | Lists the 12 V battery, gear ("Unknown" in grey when the gear is not read), car on or off, high-voltage % and temperature, tires, doors, the car-data source and Driftwood's version; with an OBD adapter also battery power and odometer. | Any |
| CAR-06 | Climate card | Shows the climate strip's buttons (CS-03) on the centre screen. | Car, Bridge |
| CAR-07 | Battery box | Shows a battery summary beside the 3D car. | Any |

### 5.5 Battery

| ID | Feature | What it does | Needs |
|---|---|---|---|
| BATT-01 | Dashboard | Shows Ocean Live's BatteryBuddy dashboard, with layouts, skins, day and night themes, units, presets, trip reset and its own Settings button. A− and A+ resize it. It has its own background picture. | Any |
| BATT-02 | Details | Shows the pack's cells, temperatures and health, and the 12 V details. | OBD |
| BATT-03 | History | Lists the trips and charging sessions Driftwood records itself (BG-05): this week's totals, and for each item its energy, efficiency, battery change, charging curve and cost. | Any |
| BATT-04 | 12 V battery guard | Grades the 12 V battery from its resting voltage and alerts you when it gets weak or critical. | Car, Bridge or OBD |
| BATT-05 | Charging card | A card above the Dashboard, Details or History view that says whether the car is charging, plugged in or not plugged in, with the charging power, battery %, range and charge limit. More opens the Start/Stop charging button, the charge-limit −/+ row and the charge-rate row. | Any, Bridge (values), Park (controls) |

### 5.6 Charge

| ID | Feature | What it does | Needs |
|---|---|---|---|
| CHG-01 | Charger map and list | Shows chargers around the car on a map with distance rings and in a list, nearest first. DC fast chargers stand out. | Net |
| CHG-02 | DC fast filter and Refresh | Shows only chargers of 40 kW or more; Refresh searches again. | Net |
| CHG-03 | Charger details | Shows the operator, address, points, access and hours, with Navigate and Copy address. | Net |
| CHG-04 | Charger status | Shows which chargers are working, using a free Open Charge Map key. Set it in Settings → Chargers (SET-24). | Net |
| CHG-05 | "Charging · from the car" card | Appears while the car is plugged in and charging. | Car, Bridge |

### 5.7 Route

| ID | Feature | What it does | Needs |
|---|---|---|---|
| ROUTE-01 | Destination | Takes a typed place, address or "lat, lon" (typing in Park only), or a pick from Favourites and Recent places. | Net, Park (typing) |
| ROUTE-02 | Trip plan | Shows battery on arrival, time, distance, numbered charging stops and a battery strip along the route. The charging stops come from 38 recognised fast-charging networks (16 European ones since build 44) and Tesla Superchargers in Europe are no longer left out; a site whose power is not listed is planned at 50 kW, with a note. | Net |
| ROUTE-03 | If the trip can't be done | Explains why and offers Find a fast charger. | Net |
| ROUTE-04 | Navigate and Favourites | Opens your maps app. Star a Recent place to keep it. | Any |
| ROUTE-05 | Learned consumption | Learns this car's consumption from your drives. | Any |

### 5.8 Navigate

| ID | Feature | What it does | Needs |
|---|---|---|---|
| NAV-01 | Search | Shows results with their distance, marks far-away ones, and shows two points for one address side by side. | Net, Sign-in, Park (typing) |
| NAV-02 | Fastest or Eco | Previews the route with both choices. Eco keeps to a lower top speed and is offered only when it takes at most 10 minutes, or 20 % of the fastest time, longer. | Net, Sign-in |
| NAV-03 | Arrival battery and charging stops | Warns when you would arrive below your reserve, and adds charging stops to the route as stops, chosen with the same network list as the Route tab (ROUTE-02). | Net, Sign-in |
| NAV-04 | Turn-by-turn | Shows a map with a next-turn banner, lanes, speed limit and arrival strip, and keeps guiding when you leave the tab. Lists the upcoming turns if the map can't start. | Net, Sign-in |
| NAV-05 | Map colours | Paints the map in your theme's colours: Auto, Day or Night. Set it in Settings → Map (SET-28). | Any |
| NAV-06 | Trips from the phone | Starts guiding a trip sent to your Ocean Live account from your phone: the car picks it up by itself, switches to the Navigate tab, says where it is going and routes from where you are, with the phone's charging stops as fixed stops. A 15-second "New trip from your phone" pill with Undo goes back to the previous trip. Ocean Live must also have turned it on for the account. | Car, Net, Sign-in |

### 5.9 Climate

| ID | Feature | What it does | Needs |
|---|---|---|---|
| CLIM-01 | Climate tiles | Shows tiles for A/C, front defrost, rear defrost, link, passenger unlink and mute. | Car, Bridge |
| CLIM-02 | Full climate controls | Controls fan, A/C, AUTO, recirculation, MAX A/C, defrosts, wheel heat, seat heat and airflow, and reads their state back. | Car, Bridge |
| CLIM-03 | Dog Mode entry | Starts Dog Mode (see FA-01); while camping mode is running the tile answers "Camping mode is on. End it first". | Car, Park |

### 5.10 Apps

| ID | Feature | What it does | Needs |
|---|---|---|---|
| APPS-01 | App grid | Lists every installed app, sorted by name, with search in Park. While driving, video apps, games, photo viewers and browsers are dimmed and the header says "Video, games and browsers open in Park." | Any |
| APPS-02 | What opens while driving | Decides which installed apps open while the car is not in Park: video apps, games, photo viewers and web browsers wait for Park; every other app opens at any speed. Ocean Live apps, Google Maps, Waze, OsmAnd, Spotify, YouTube Music, Pandora, Pocket Casts, ABRP, NewPipe, CoastPlay and AutoKit always open. | Any |
| APPS-03 | Send to car | Opens Send to car (see FA-03). | Any |
| APPS-04 | Shortcut list | Lists, below the app grid: Help (SH-56), Look, Driving, Driver display, Profiles, Voice, Updates, Send to car (FA-03) and All settings, under a Driftwood Store card. | Any |

### 5.11 Store

| ID | Feature | What it does | Needs |
|---|---|---|---|
| STORE-01 | Your library, Browse, Updates | Offers a small store of open-source apps that run on the car, with search and categories. | Net |
| STORE-02 | Install | Runs installs one at a time, always through Android's install screen. | Park |
| STORE-03 | Install from file | Installs an APK or app bundle (.apks, .xapk, .apkm) that you pick, after you check its name and version. | Park |
| STORE-04 | Prime Video tile | Opens Prime Video (see FA-02), or offers Firefox. | Car |

### 5.12 Status

Shown only with Driftwood hardware.

| ID | Feature | What it does | Needs |
|---|---|---|---|
| STAT-01 | Driftwood link | Shows the supervisor, serial link, protocol and frame rates. | HW |
| STAT-02 | Power and screen | Shows the power state, whether Driftwood is on screen, and the factory setting. | HW |
| STAT-03 | Firmware and access | Shows the supervisor firmware, video card firmware and developer access (HW-08). | HW, Net |
| STAT-04 | nRF9151 radio (Harbor) | Shows the firmware, signal, LTE, GNSS, last check-in, paired phones and bootloader. | HW |
| STAT-05 | Video card | Shows the links to the head unit and the display, factory bypass, relays, DIP switch and takeover. | HW |

### 5.13 Road

In beta.

| ID | Feature | What it does | Needs |
|---|---|---|---|
| ROAD-01 | Road view | Shows lanes, vehicles with brake lights, road works and your cruise gap, as driver assist reports them, with every object's position refreshed four times a second; when the only objects around are standing beside the road, the page says "Only objects beside the road right now". Read only. | Car, Bridge |
| ROAD-02 | Raw values and recording | Shows raw values and records three minutes when you long-press the title. | Car, Bridge |

## 6. Settings

Each row is one settings group, in the order the groups appear. Car-only groups are hidden on other devices. On Driftwood hardware three more groups appear at the top: Screen, Driftwood link and This Driftwood (HW-06).

| ID | Feature | What it does | Needs |
|---|---|---|---|
| SET-00 | Help | Opens the built-in guide (SH-56). | Any |
| SET-02 | Car data → Source | Sets the car-data source (this car's head unit, an OBD adapter, or Demo car), the battery variant and the adapter. | Any |
| SET-01 | Demo mode | Not a group of its own: pick *Demo car* inside Car data (SET-02). Shows sample car data on the screens. | Any |
| SET-35 | Fault code descriptions | Looks up fault codes: module, likely causes, what to do. Sits between Car data and Driver display in the list. | Car, Net |
| SET-03 | Driver display | Sets Show on driver display, which screen, units, warning lights and turn-by-turn rows (see DD-01 to DD-09). The units start from the same country default as the Route planner (SET-29). | Any |
| SET-04 | Driftwood while driving | Offers: keep Driftwood on screen in Drive; on top in every gear; open Driftwood instead of Fisker's home; free memory at start; open FiPilot's speed warning at start; set climate to Auto at start (teach it first); Driftwood climate strip (CS-01). | Car |
| SET-05 | Start with the car | Picks apps to open when the car starts. Away from Park, they wait until Driftwood's list of app kinds is loaded, for up to 30 s. | Car |
| SET-06 | Close apps in the background | Closes background apps after a delay (10 s, 30 s or 2 min), with a never-close list and an option to keep apps that are playing or navigating. Off by default. | Car |
| SET-07 | Automatic heated seats | Turns on heating once per start when the outside temperature is below a set value. Settings: driver level, passenger seat, steering wheel, step-down over 30 minutes. | Car, Bridge |
| SET-36 | Camping mode | For resting or sleeping in the parked car: set the battery minimum (20 % to begin with, 10 % at the lowest) and the time limit (10 h to begin with, 24 h at most), switch Screen off, Quiet, Lights off, Keep fresh air and a Dry mode length (Screen off and Keep fresh air are on to begin with, the others off), read and agree to the terms once, then tap "Start camping mode". Driftwood asks for climate AUTO once and, as chosen, mutes the car, switches the lights off, keeps fresh air coming and runs the A/C against fogged windows; it keeps its screen awake and watches the battery until the mode ends by itself (BG-16) or with "Turn camping mode off". Without the vehicle-data bridge only a limited mode starts: the screen goes dark and Driftwood falls silent, nothing else. | Car, Park, Bridge (climate, lights and sounds) |
| SET-08 | Car buttons | Lets Driftwood use the car's steering-wheel controls (BTN-01 to BTN-07): the rockers, the pads, the Home key and the "floating buttons" beside the wheel. Learn a mapping, keys over other apps, held and flipped variants, and a "Keys over AutoKit" switch (on by default) that lets Driftwood keep the car's keys while AutoKit is in front. Also holds Button lights, Ambient lighting and Screen at start. | Car |
| SET-09 | Fisker's launcher | Removes Fisker's launcher, so only Driftwood is left, or brings it back. Reversible. Below the button, shows the two shell commands to run yourself, each with a Copy button. | Car, Park, Bridge |
| SET-10 | Charging | Sets the charge rate (8, 16 or 32 A) and the charge limit (50–100 %), and starts or stops charging. "Plugged in" is judged from the charge-cable code or the charge-plug lamp. | Car, Park, Bridge |
| SET-11 | Tires | Shows the four tire warning lamps ("Off" or "On (n)") and the calibration state ("Calibration: code N (before: code M)"), and resets tire pressures, which starts the car's calibration; the reset is confirmed with "Calibration started" when the car's calibration code changes within 5 s. | Car, Bridge (values), Park (reset) |
| SET-12 | ABRP live data | Sends battery, speed, position and power to A Better Routeplanner. | Net |
| SET-13 | Profiles | Adds, renames and manages drivers; links them to an Ocean Live account; holds car climate profiles and the key fob (IN-03). | Any, Sign-in (to link) |
| SET-14 | Theme | Offers 13 dark looks in two rows (Classic and Fun), applied at once, and ends with the Galaxy theme block (SET-37). While the Galaxy is showing, "✓ In use" stays on the look you chose. | Any |
| SET-37 | Galaxy theme (inside Theme) | Puts the whole look into deep space with a ringed planet, stars and glowing blue, green and red accents. Off, On, or Only on May 4 (the default): on for May 4, your own look back on May 5; picking a look while it shows turns it off for the day. Comes with a light-blue rim on Driftwood's climate strip (CS-01), a blade-shaped light bar on the driver display (DD-03) and, in Park with Motion effects on (SET-15), drifting stars and a streak when you change tabs. | Any |
| SET-15 | Motion effects | Controls the moving background and animations. With the Galaxy theme on, the drifting stars and the streak on a tab change also wait for Park. | Any |
| SET-16 | Road view | Controls the Road card on Home (HOME-08). | Car, Bridge |
| SET-17 | Quick settings | Controls the swipe, showing over other apps, and notes (see SH-39). | Any |
| SET-26 | Wi-Fi | Joins a hotspot or home Wi-Fi (pick the network, type the password, tap Connect), and holds a button that opens Android's Wi-Fi settings. The status line says "Checking…" until the first reading, and Connect stays greyed while a connection attempt runs. | Car |
| SET-18 | Driving side | Sets left- or right-hand drive (SH-14). | Any |
| SET-19 | Dock position | Moves the dock with a slider (SH-13). | Car |
| SET-20 | Dock tabs | Shows one switch per tab (SH-12). | Any |
| SET-21 | Dock shortcuts | Picks up to four shortcuts and holds "Climate strip on the dock too" (see SH-20 to SH-24). | Any |
| SET-22 | 12 V battery | Turns 12 V alerts on or off. | Car |
| SET-23 | Trips | Sets the price per kWh and clears the trip history. | Any |
| SET-24 | Chargers | Holds the Open Charge Map key (CHG-04). | Net |
| SET-25 | Voice | Sets up voice (see section 7). | Any |
| SET-27 | Copilot | Sets up the copilot (see section 8). | Sign-in |
| SET-28 | Map | Sets the map colours: Auto, Day or Night (NAV-05). | Any |
| SET-29 | Route planner | Sets "Arrive with at least", "Reach each stop with", "Chargers to plan with", consumption and units. The units apply to all of Driftwood and the voice replies; until you choose, they follow the head unit's country: Miles in the United States, the United Kingdom and the other mile countries, Kilometres everywhere else. | Any |
| SET-30 | Updates | Offers "Install updates by themselves", beta updates, CoastPlay switches and Check for updates now. | Any |
| SET-31 | About | Shows the version and credits, and holds Show the tour again (GS-02), Drive check (SET-32) and Developer options (section 14). | Any |
| SET-32 | Drive check | Checks that driving features are set up, with Send report. Its "Recent screen changes" list also shows which gear source Driftwood uses, each refused or sent change to the car, when a software update is being installed and an AutoKit come-back (BG-15). | Car |
| SET-33 | Dashcam (test) | Turns recording on or off and sets where to record (the car's storage or a USB stick), clip length, space for the loop and camera. Deletes saved clips. | Dev, Cam |
| SET-34 | Developer tools | Opens the developer tools (see section 14). | Dev |

## 7. Voice

Open from Settings → Voice (SET-25) or the mic button (SH-04, SH-41).

| ID | Feature | What it does | Needs |
|---|---|---|---|
| VC-01 | Voice commands | Recognises commands on the car: tap the mic and speak. Needs a one-time download of the voice model (about 40 MB). | Net (model download) |
| VC-02 | Screens | Opens screens: "Open media", "Show the battery", "Go to settings", or a tab's name. | Any |
| VC-03 | Apps | Opens apps: "Open Spotify", or an app's name. Video apps, games and browsers open in Park only, and Driftwood answers "Video, games and browsers open in Park." | Any |
| VC-04 | Music | Controls music: play, pause, next, previous, louder, quieter. | Any |
| VC-05 | Charging | Finds chargers: find a charger, nearest fast charger, navigate to the nearest charger. | Any, Net |
| VC-06 | Questions | Answers questions about battery, charging, range, 12 V and outside temperature. | Car |
| VC-07 | Other | Handles "What can I say?", "Help" and "Cancel". | Any |
| VC-08 | Navigation | Controls navigation: "Stop navigation", "Mute directions", "Unmute directions". | Sign-in |
| VC-09 | "Hey Nova" | Starts a command without touching the mic. Listens only while the screen is on. Off by default. | Any |
| VC-10 | Natural voice | Replies in a natural voice from Ocean Live's server. | Sign-in, Net |
| VC-11 | Pause music while listening | Pauses music while the mic is open, then resumes only what it paused. | Any |
| VC-12 | Test microphone | Checks how Driftwood opens the car's microphone; "Grant it" gives the permission. | Car |

## 8. The copilot

Open from Settings → Copilot (SET-27), the copilot card on Home (HOME-05), or by voice.

| ID | Feature | What it does | Needs |
|---|---|---|---|
| CP-01 | Turn on and sign in | Turns on the copilot. You sign in with a code sent by email. | Sign-in, Park (sign-in) |
| CP-02 | Ask in your own words | Answers questions about battery, range, 12 V, trips, chargers (near, on the way, with coffee or restrooms) and weather. | Sign-in, Net |
| CP-03 | Plan and start a trip | Plans a route with charging stops and starts navigation, with the same charging-stop list as the Route tab (ROUTE-02). | Sign-in, Net |
| CP-04 | Follow-up | Takes a follow-up question within about 90 seconds. A daily limit applies. | Sign-in, Net |
| CP-05 | Fallback | Answers with the closest voice command when Ocean Live can't be reached. | Any |

## 9. Outside the menus

### 9.1 Car buttons

| ID | Feature | What it does | Needs |
|---|---|---|---|
| BTN-01 | Steering-wheel rockers | Sets driver temperature, passenger temperature, fan and volume up or down. | Car, Bridge |
| BTN-02 | Steering-wheel pads and Home key | Uses the left and right pads (four directions) and the Home key, each with a short and a long press. | Car |
| BTN-03 | Choose what each button does | Assigns an action to each button in Settings → Car buttons (SET-08): volume, next or previous track, play or pause, Home, driver or passenger warmer or cooler, fan, rotate the screen, or nothing. | Car |
| BTN-04 | Volume roller and scroll wheel | Keeps the volume roller and scroll wheel working while another app other than AutoKit is in front. Over AutoKit they work only through "Keys over AutoKit" (BTN-07), when its switch is on. | Car |
| BTN-05 | Left to Fisker by default | Leaves the buttons to Fisker: until you change the "Use the car's buttons" setting (SET-08), they act only when Fisker's launcher is not installed. | Car |
| BTN-06 | Passed through while adjusting | Passes the left wheel and pad to the car during steering-wheel adjustment (CAR-04). | Car |
| BTN-07 | Keys over AutoKit | Keeps the car's keys working while AutoKit is in front: Driftwood holds the key focus with an invisible window, so the volume roller and every key with an action (the defaults included) act in Driftwood, media next, previous and play or pause still go to the app that plays (CarPlay), Back and every touch go to AutoKit, and any other key is dropped. On by default; no window in Reverse or while Driftwood's drive screen shows. Switch it in Settings → Car buttons (SET-08). | Car |

### 9.2 Other entry points

| ID | Feature | What it does | Needs |
|---|---|---|---|
| IN-01 | Hold a floating button | Opens Fisker's own screen (see SH-40), which stays until you open Driftwood again. | Car |
| IN-02 | Car start | Opens Driftwood, closes background apps, sets climate to Auto and opens FiPilot's page when the car starts (see SET-04 to SET-06). | Car |
| IN-03 | Key fob | Switches driver, seat heating or climate profile when a profile is linked to a key fob (SET-13). | Car |
| IN-04 | Plugging in a phone | Sends an iPhone to CoastPlay (INT-01) for wired CarPlay. An Android phone stays in file transfer. | Car |
| IN-05 | Notifications | Shows the dashcam's "Save last minute" and Stop (BG-06), and "Update ready – tap to install". | Any |

## 10. Full-screen activities

The **Where** column shows where each activity opens from.

| ID | Feature | What it does | Where | Needs |
|---|---|---|---|---|
| FA-01 | Dog Mode | Shows a full-screen notice for a pet in a parked car: set and outside temperature, climate state, battery, and time left alone. Warns if the climate is off or the battery is low. Cannot start while camping mode is running ("Camping mode is on. End it first"). | Climate tab (CLIM-03) | Car, Park |
| FA-02 | Prime Video | Shows Amazon's site full screen with no address bar. Pauses and hides outside Park. | Watch tab (WATCH-02), Store tab (STORE-04) | Car, Park, Net |
| FA-03 | Send to car | Gets a file from your phone into the car's Downloads folder when you scan a code. On the same Wi-Fi, files come straight from the phone (up to 10 files, 500 MB each). Through the internet, you get a link for one file (200 MB). Received files can be opened, installed or deleted. | Apps tab (APPS-03), quick settings (SH-37) | Any |
| FA-04 | Driftwood Link (screen sharing) | Shows a phone's screen on the car and passes touches back. | Watch tab, AI box card (WATCH-05) | Any |
| FA-05 | AI box mirroring | Shows and controls an Android AI box over USB or Wi-Fi. | Watch tab (WATCH-05) | Any |
| FA-06 | Stream test | Plays a test video stream. | Developer tools (section 14) | Dev |

## 11. Other apps

| ID | Feature | What it does | Needs |
|---|---|---|---|
| INT-01 | CoastPlay | Runs CarPlay and Android Auto as a separate app. Driftwood installs and updates it; the Swap button (SH-42) switches to it. | Car, Net |
| INT-02 | Maps apps | Works with Organic Maps, OsmAnd, Google Maps, Waze and ABRP; all five open while driving. Driftwood reads Google Maps' and Waze's directions for the driver display (DD-04). | Any |
| INT-03 | Music and video apps | Works with Spotify, YouTube Music, Pandora, Pocket Casts and TuneIn; NewPipe, NewPipe Legacy, Tubular, NewPipe Enhance, SmartTube, GrayJay, LibreTube and Xtra; Jellyfin, VLC and mpv. Video apps wait for Park; NewPipe opens while driving. | Any |
| INT-04 | Firefox | Runs streaming sites (WATCH-03) and the Prime Video web app (WATCH-02). | Any |
| INT-05 | Voice for map apps | Installs the free eSpeak voice so map apps can speak. | Car, Net |
| INT-06 | Ocean Live account | Links profiles (SET-13), the copilot (section 8), the natural voice (VC-10) and trips sent from your phone (NAV-06) to your Ocean Live account. | Sign-in |
| INT-07 | AutoKit | Opens the AutoKit CarPlay app at any time, like CoastPlay: never dimmed in Apps, never refused by voice, a dock shortcut or Start with the car, and never covered by the drive screen (BG-12). When the car's own driving lock or Fisker's home hides AutoKit as the car leaves Park, Driftwood brings it back in front (BG-15); with "Keys over AutoKit" on, the car's keys keep working over it (BTN-07). | Any |

## 12. Driftwood hardware

Covers Harbor, Flare, Quasar and Buoy.

| ID | Feature | What it does | Needs |
|---|---|---|---|
| HW-01 | Screen takeover | Puts Driftwood's picture on the car's display through a video card. DIP switch 4 turns it off; Reverse always shows the car's camera. | HW |
| HW-02 | Supervisor link | Keeps a serial link with heartbeats, power state and shutdown. | HW |
| HW-03 | Firmware updates | Updates the supervisor, video card and nRF9151 firmware from Settings → Updates (SET-30). | HW, Net |
| HW-04 | nRF9151 radio | Provides LTE and GNSS, paired phones and a bootloader. | HW |
| HW-05 | Status tab | Shows the hardware's status (see STAT-01 to STAT-05). | HW |
| HW-06 | Hardware settings | Adds the Settings groups Screen, Driftwood link and This Driftwood: show Driftwood when the car starts, serial port, product. | HW |
| HW-07 | Phones | Handles remote commands for phones through Driftwood Harbor. | HW |
| HW-08 | Developer access | Handles check-in and a lease for developer hardware. | HW, Net |

## 13. Background behaviour

| ID | Feature | What it does | Needs |
|---|---|---|---|
| BG-01 | Reading the car | Reads the gear from the car's gear signal through the vehicle-data bridge when that reading is fresh and valid, otherwise from the car service or the car's own log; speed and ignition from the car service; battery, range and cruise values from the car's own messages. Other sources: an OBD adapter, Driftwood hardware, or Demo. | Car, Bridge (gear signal) |
| BG-02 | Setting itself up | Asks at start for the permissions Driftwood needs, turns on its own services and loads the list of app kinds (APPS-02) in the background. On the car, every time Driftwood starts its connection to the car, it also restores the side-camera state (BG-19), reloads the software-update baseline (BG-18) and checks how camping mode ended. | Car |
| BG-03 | Self-update | Checks for updates about every 6 hours and installs them in Park through Android's install screen. | Net |
| BG-04 | Live data | Reads values for the screens several at a time. The Battery tab's Charging card (BATT-05) reads the charging state about every 2 s while the tab is on screen. | Car, Bridge |
| BG-05 | Trip and charge history | Records trips and charging sessions for Battery → History (BATT-03). | Any |
| BG-06 | Dashcam loop recording | Records 1–5 minute clips while in Drive, with "Save last minute" (see SET-33). | Cam |
| BG-07 | Automatic heated seats | Runs the automatic heated seats (see SET-07). | Car, Bridge |
| BG-08 | Start automations | Runs the start automations (see SET-04 and SET-05). | Car |
| BG-09 | Closing background apps | Closes background apps (see SET-06). | Car |
| BG-10 | Remote diagnostics | Lets Ocean Live run checks on this car, if you opt in. | Car, Net |
| BG-11 | Reports | Uploads car probe and performance reports when you choose Upload (see DEV-04 and DEV-06). | Net |
| BG-12 | Drive cover | Puts Driftwood's drive screen over a video app, game, photo viewer or browser that is in front once the car is known to be driving. Audio keeps playing. Never in Reverse, never over AutoKit, CoastPlay or the always-allowed apps. | Car |
| BG-13 | Phone-trip check | Checks Ocean Live every 10 to 30 seconds for a trip sent from your phone (NAV-06) while you are signed in, online and the screen is on, and waits longer after a refusal. Sends nothing when signed out. | Car, Net, Sign-in |
| BG-14 | One main screen | Keeps one copy of Driftwood's main screen: when Driftwood opens, any other Android task that is a plain copy of that screen is closed, and a request to open Driftwood (floating Home button, start with the car, coming back after a drive) brings the existing screen to the front. | Any |
| BG-15 | AutoKit comes back | Brings AutoKit back in front when the car's own screens hide it without the owner asking: the car's driving lock, Fisker's home, or Driftwood's own screen coming up by itself. Relaunches AutoKit 0.6 s after the cover, once the car is out of Park and not in Reverse. Gives up if the car is still in Park 1.5 s after the cover, after 2 minutes, or when the owner opens another app or taps a floating button or a Back key; two attempts are at least 15 s apart. No setting; the only trace is the Drive check log (SET-32). | Car |
| BG-16 | Camping mode guard | While camping mode (SET-36) runs, checks the gear every second and the battery, the 12 V battery, the power mode and the bridge every 5 seconds, and ends the mode when the car leaves Park (or the gear is unknown for 10 s), the power mode says it is powering down, the time limit is over, the battery is below the minimum or the 12 V below 12.0 V on two readings, the battery reading or the bridge is missing for two readings, or its own check fails; then the owner is told why. Nothing is sent to Ocean Live. | Car, Park, Bridge |
| BG-17 | Putting the car's settings back | After camping mode ends, or after Driftwood restarts with a pending restore, writes the mute state, chime and alert volumes, interior lamp timer and ambient lighting that camping mode changed back to the car, reads each one back and keeps trying every 5 s (after 12 passes every 60 s) until everything is back; a setting the owner changed in the meantime is left alone, and after the third failed pass the owner is told once: "Not back to normal yet: …". The climate, the A/C of Dry mode and fresh air are left as they are. | Car, Bridge |
| BG-18 | No car writes during a software update | Refuses every write to the car through the vehicle-data bridge (climate buttons and temperatures, volume, backlight, ambient lighting, charge rate and limit, Start/Stop charging, tire reset, steering-column adjustment, the camera views and the developer Set) while the car reports that a software update is being installed, and answers "refused: the car is installing a software update". Reads go on. | Car, Bridge |
| BG-19 | Side camera closes itself | Closes a left or right camera view that Driftwood opened (SH-23) as soon as the car leaves Park or exceeds 16 km/h, retries every 2 s for about two minutes and then every 30 s, finishes a cancel that was left half-done, and closes a view that was still open before Driftwood restarted. No setting and no toast; the Drive check log (SET-32) shows the reason. | Car, Bridge |
| BG-20 | Map style list request | Asks Ocean Live which map styles it offers when the signed-in Navigate tab loads its map, at most once every 10 minutes; the request carries the car's last known position rounded to a whole degree (nothing is sent signed out, offline or without a recent fix). | Net, Sign-in |

## 14. Developer tools

Open from Settings → About → Developer options (SET-31). With it on, the Settings list gains two groups after About: **Dashcam (test)** (SET-33) and **Developer tools**, which is a single button, *Open developer tools*. That button opens a page of 21 collapsible groups, shown one after another as in the table below, plus *Stream test (Driftwood Box)* (FA-06). The rows below keep the code-level grouping; the group names on the page are listed in each row.

| ID | Feature | What it does | Needs |
|---|---|---|---|
| DEV-01 | ADB tools | Six page groups: **ADB on this car** (status of the car's debug service), **ADB to my computer** (bridge over Wi-Fi or Bluetooth, with an address field and a switch), **Remote diagnostics** (BG-10), **App library**, **Install an app**, **Commands** (run a command; switches for the Wi-Fi, Bluetooth and reverse bridges). | Dev, Car |
| DEV-02 | Car controls (test) | Offers test buttons for climate, windows, recirculation, ambient light and seat heat through Fisker's Alexa. | Dev, Car |
| DEV-03 | Checks | Six page groups: **Climate check**, **Media sources check**, **Home screen**, **Newer Android check**, **App crashes**, **Memory**. | Dev, Car |
| DEV-04 | Car checks | Five page groups: **Boot lock** (the boot state; reads *Unknown* on a unit that does not report it), **Back button**, **System screens** (the car's own hidden service screens), **Network check**, **Car probe** (a probe you can upload). | Dev, Car |
| DEV-05 | Car data (VHAL) | Lets you browse every vehicle property Driftwood knows through the bridge (653 more than in build 39, among them 641 read-only and 12 gated, each with its own category button) and try the 236 settable ones in Park. | Dev, Bridge |
| DEV-06 | Performance | Shows start time, frame times, memory and app size, with Compile now and a report. | Dev |
| DEV-07 | Dashcam (test) | Opens the dashcam test settings (see SET-33). | Dev, Cam |
