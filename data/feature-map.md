# Driftwood feature map: by menu, and how to get there

**App:** Driftwood 2.3.1 (build 53), Ocean Live's launcher and companion app for the Fisker Ocean's centre screen.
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
| Bridge | Needs the vehicle-data bridge on the head unit. |
| Sign-in | Needs a free Ocean Live account. |
| Net | Needs an internet connection. |
| OBD | Needs a Bluetooth OBD adapter. |
| Cam | Needs a camera on the device. |

---

## 1. Getting started

| ID | Feature | What it does | Needs |
|---|---|---|---|
| GS-01 | Install | Installs Driftwood from Ocean Live's small USB key. Its Setup app downloads the newest Driftwood, checks that Ocean Live signed it, and hands it to Android's install screen. | Car, Park, Net |
| GS-02 | First-start tour | Runs a 10-step tour: welcome, driving side, set-up, floating Back and Home buttons, home screen and driving, music access, a voice for map apps, climate strip, dock position, done. The set-up step checks the car data bridge (button "Set up", see GS-05) and the permissions ("Try again"), and the music step says that the same access lets quick settings list the notifications of your other apps. While a check is being read it shows "…", then "On" or "Not yet" with a button such as "Do it for me", "Turn on" or "Install the voice". Replay it from Settings → About → Show the tour again (SET-31). | Car, Net (bridge download) |
| GS-03 | What needs Park | Lets every Driftwood tab be opened and read while driving, along with CoastPlay, NewPipe audio, voice and the copilot, and with every installed app that is not a video app, game, photo viewer or browser (APPS-02). Makes individual actions wait for Park: video apps, games, photo viewers, browsers, typing a destination, Store installs, copilot sign-in, file pickers and start-of-drive automations. A feature's Needs column (SH-38, WATCH-02, CAR-04, CLIM-03) says when it waits. | Car |
| GS-04 | Where Driftwood runs | Runs as the full app on the car. On Driftwood hardware it drives that box. On any other Android device the dock offers only Home, Media, Battery, Apps and Settings; each feature keeps the needs listed in its own row. | Any |
| GS-05 | Car data bridge set-up | Installs and starts the vehicle-data bridge from inside Driftwood: the tour's set-up step has a "Car data bridge" check with a Set up button that downloads the bridge from Ocean Live, checks it, hands it to Android's install screen, and on the second tap starts it, waits for it to answer and grants Driftwood's permissions through it. The check shows "On" as soon as a bridge answers. | Car, Net, Park (to install) |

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
| SH-12 | Hide tabs | Hides tabs from the dock in Settings → Dock tabs (SET-20). Home and Settings cannot be hidden. A hidden tab stays hidden everywhere: Home's quick tiles leave it out, the Apps tab shows "Store is hidden" for the Store, and the dock's Climate key opens Climate, else Car, and says "Switch on Climate or Car in Settings, Dock tabs" when both are hidden. | Any |
| SH-13 | Dock position | Slides the dock so it sits just above the climate buttons. Set it in Settings → Dock position (SET-19). Other apps end at the dock too, Chrome included. | Car |
| SH-14 | Driving side | Moves the dock, floating buttons and climate controls for left- or right-hand drive. Set it in Settings → Driving side (SET-18). | Any |

### 2.3 Dock shortcut strip

| ID | Feature | What it does | Needs |
|---|---|---|---|
| SH-20 | Shortcut strip | Holds Climate, AUTO, Defrost and up to four shortcuts of your choice. On the car it sits on the climate display while Driftwood's climate strip is showing; otherwise at the foot of the dock. Without Fisker's app, or with its launcher disabled, the Climate key opens Driftwood's Climate tab, or the Car tab when Climate is hidden. | Any |
| SH-21 | Choose shortcuts | Lets you choose the shortcuts in Settings → Dock shortcuts (SET-21), or by long-pressing the strip in Park. Choices: Climate AUTO, FiPilot speed warning, Driver display directions, Day or night, Do not disturb, Dashcam, Fisker's screen, Surround view, 3D view, Left camera, Right camera, Cameras, Settings, a favourite app. While driving, a favourite app that waits for Park shows "<App>: video, games and browsers open in Park". | Any |
| SH-22 | Fisker-backed shortcuts | Offers Climate AUTO, FiPilot, Driver display directions, Fisker's screen, Surround view, 3D view, Left camera and Right camera only while Fisker's app is on the car and enabled in Android's app settings. The Dashcam shortcut is offered only with Developer options on. While Fisker's app is away, the strip's Climate key opens Driftwood's own Climate or Car tab. | Car |
| SH-23 | Camera-view shortcuts | Opens Fisker's own surround or 3D view by pressing Fisker's button in Park. Left camera and Right camera ask the car for its side camera view through the vehicle-data bridge, only with a tap under 10 s old, in Park (confirmed by the car's gear signal and the head unit), standing still (under 0.5 km/h), Demo off and while no software update is being installed (BG-18); a refusal names its reason ("Left camera didn't open (refused: …)"). While a side view is showing, the same shortcut closes it in any gear, and the view also closes by itself when the car leaves Park or goes above 16 km/h (BG-19). | Car, Park (opening), Bridge (left and right camera) |
| SH-24 | Strip on the dock too | Also shows the shortcut strip at the foot of the dock on the car, when "Climate strip on the dock too" is on in Settings → Dock shortcuts (SET-21). | Any |
| SH-25 | Cameras shortcut | A shortcut "Cameras" for the strip, chosen in Settings → Dock shortcuts (SET-21), that opens the live cameras page. Unlike the camera-view shortcuts (SH-23) it is not Park-only, and it is offered on the car's centre screen without Driftwood hardware, whether or not the bridge has cameras. | Car |

### 2.4 Quick settings

Pull down from the top edge of the screen.

| ID | Feature | What it does | Needs |
|---|---|---|---|
| SH-30 | Quick settings sheet | Shows the clock, outside temperature, charge and 12 V at the top, with tiles below. Drag up, tap outside or press Back to close it. | Any |
| SH-31 | Wi-Fi and Bluetooth | Turns Wi-Fi and Bluetooth on; a second tap turns them off. Hold a tile for more options. | Any |
| SH-32 | Day or night, volume, brightness | Switches between day and night with a toggle, and sets volume and brightness with sliders; on a car with the vehicle-data bridge the volume slider sets the car's own volume (0 to 40), otherwise Android's media volume; after you let a slider go it keeps your value for up to 2.5 seconds, then shows what the car or the system really has. | Any; Bridge (the car's own volume) |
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
| SH-43 | "Driftwood back button" | Runs the floating buttons as an Android accessibility service. Switch it on from the tour (GS-02) or in Android's Accessibility settings. When the service is not running although it is switched on, Driftwood switches it off and on again with one command over the car's ADB that survives a cut connection, and keeps retrying for up to 6 minutes before it notes in the Drive check log (SET-32) that it could not. The same service brings AutoKit back when the car's own screens hide it (BG-15), holds the car's keys over AutoKit (BTN-07) and lends its window access to camping mode's chip and dark screen (SH-57, SH-58), so they all need it on. | Car |

### 2.6 Cards and prompts that appear on their own

| ID | Feature | What it does | Needs |
|---|---|---|---|
| SH-50 | "Who's driving?" | Asks who is driving when Driftwood starts or the car wakes, if there is more than one driver. | Car |
| SH-51 | Update progress card | Shows update progress in a floating card over every tab: downloading, checking, waiting for Park, installing, done; when an install cannot go on it says why and offers Retry. | Any |
| SH-52 | 12 V alert | Shows a message and highlights the 12 V card on Home (HOME-04) when the 12 V grade gets worse. | Car |
| SH-53 | Home hint | Shows a small hint to make Driftwood the home screen, and hides it by itself after 30 seconds. | Car |
| SH-54 | Safe-start notice | Shows "Driftwood restarted after repeated crashes – some features paused". | Any |
| SH-55 | Voice panel | Shows the listening panel and its replies (see section 7). | Any |
| SH-56 | Built-in guide | Opens the Driftwood guide, with a button for every tab, setting and action. It has 22 sections and 124 entries, among them The five spaces, Moving from a test build, The vehicle-data bridge, Car data and a Settings reference; a search field finds entries by their words. Open it from Settings → Help (SET-00) or by saying "help". | Any |
| SH-57 | Camping mode status chip | While camping mode runs (SET-36), a small chip at the top of every screen shows "Camping · <time on> · used <N>% · <battery>%" with an Off button, plus a warning line when a part needs attention; after the mode ends, the same chip shows "Camping mode ended: <reason>. …" with an OK button until the car leaves Park. | Car, Park |
| SH-58 | Camping mode dark screen | With camping mode's Screen off option on, the centre screen goes black at its lowest backlight after 30 seconds of camping mode in Park; a touch (or a warning) wakes it for 30 seconds. | Car, Park |
| SH-59 | May the 4th intro card | Covers the screen once a year on May 4, in Park, while the Galaxy theme (SET-37) is on: "A long time ago, in a car not so far away…", "DRIFTWOOD", "Happy May the 4th." with "Let's go" (keeps the Galaxy) and "Back to my theme" (turns it off for the day). | Any, Park (to show) |
| SH-60 | Notifications in the sheet | Lists the latest notifications of your other apps under the tiles (at most 20, never saved or sent) while Show notifications is on in Settings → Quick settings; tap one to open it, swipe it away to dismiss it. Nothing opens while the car is driving, and a notification from a video, game or browser app opens only in Park. | Any; Park (opening while driving, and video, game and browser apps) |

## 3. The climate display

The climate display is the car's second screen.

| ID | Feature | What it does | Needs |
|---|---|---|---|
| CS-01 | Driftwood's climate strip | Shows Driftwood's own strip over Fisker's on the climate display, with three pages (Climate, Heat, Air) that you swipe left and right; in the Galaxy theme it has a light-blue rim. Driftwood keeps trying to put it up while the climate display is missing or "Display over other apps" is not allowed (after 5 s, 15 s and 60 s, then every minute, and at once when the display appears). Swap to Fisker's strip from quick settings (SH-36). Switch it off in Settings → Driftwood while driving (SET-04). | Car, Bridge |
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
| DD-02 | Which screen | Picks the screen automatically, or offers one button per connected display. The chosen screen is remembered by its name and size as well as by its number, and starting it is tried up to three times. | Any |
| DD-03 | Gauges and telltales | Shows speed, gear, charge and range, power and regen, trip meter, warning lights and turn signals, with a light bar under the speed that follows the look (a blue blade in the Galaxy theme). The trip meter counts only while the car is known and starts a new trip after 15 minutes without car data. The turn arrows fade with Motion effects on and blink with it off, and the power figure is left out while driving when the car's own feed reports the charge rate as the power. | Any |
| DD-04 | Next-turn directions | Shows the turn icon, distance and road, fed by Driftwood's Navigate tab (NAV-04) or by Google Maps and Waze (INT-02). CoastPlay's own directions hold Driftwood's back for 10 minutes at most after its last sign that it is up. | Any |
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
| HOME-07 | Now playing | Shows the title, artist, artwork and a Play or Pause button of what is playing; tapping the card opens the Media tab, but only while that tab is shown in the dock; without notification access it says "Allow notification access to see what's playing" with an Allow button. | Any |
| HOME-08 | Road card (optional) | Shows a small Road view (ROAD-01) on Home, with a short status at the top right such as "No vehicles reported" or "Roadside only". Set it in Settings → Road view (SET-16). | Car, Bridge |
| HOME-09 | Quick tiles | Shows up to four tiles under the battery card, one for each tab you can open: Climate (while Climate or Car is shown), Charge or Battery (while Charge, Battery or Car is shown), CoastPlay when it is installed, else Apps, and Home (while Navigate is shown) or Media; a tile whose tab is hidden in the dock is not drawn, and with none left there is no row. | Any |

### 5.2 Media

| ID | Feature | What it does | Needs |
|---|---|---|---|
| MEDIA-01 | Now playing controls | Shows large Previous, Play/Pause and Next buttons that control whatever app is playing, and follows the app that starts playing: a player shown while paused is left when another app plays a titled track, and the shown player is kept through its own track changes. Without notification access it says "Allow notification access to see what's playing" with an "Allow access" button. | Any |
| MEDIA-02 | App or Bluetooth source | Picks the source: an app, or a paired phone, with Connect, Disconnect and Pair a new phone. With Bluetooth chosen, Driftwood finds the phone's audio by itself, keeps trying for about 11 minutes and tries again whenever Android's list of media sessions changes; when the phone's audio goes it says "Bluetooth audio disconnected" and starts again. A newly paired device is connected only if it is an audio source such as a phone. | Any |
| MEDIA-03 | Karaoke | Shows the song's words in time with the music, from LRCLIB. When the words cannot be fetched it says "Couldn't get the words. Trying again…" and tries again after 5 s, 15 s, then every 30 s while the panel is open. | Net |
| MEDIA-04 | Music app chips | Opens installed music apps: Spotify, Apple Music, Amazon Music, YouTube Music, Pandora, Pocket Casts and TuneIn. Spotify, YouTube Music, Pandora and Pocket Casts open while driving; the others follow the rule for installed apps (APPS-02). | Any |
| MEDIA-05 | Cover art for songs without a picture | Shows a cover for a song whose app sends no picture (a phone playing over Bluetooth) by looking its artist and title up once at Apple's iTunes Search and keeping the picture in memory. On by default; switch it off in Settings → Media → "Look up cover art online". | Net |

### 5.3 Watch

| ID | Feature | What it does | Needs |
|---|---|---|---|
| WATCH-01 | Video apps | Lists YouTube (NewPipe, LibreTube) and Twitch (Xtra) apps. Each row has Install, Get Firefox or Open. NewPipe opens in any gear; the others open in Park only, and out of Park the tab says "Video, games and browsers open in Park." instead of opening them. | Any, Park (opening, except NewPipe) |
| WATCH-02 | Prime Video | Opens Amazon's site full screen in Driftwood's own player (see FA-02) or in Firefox. Plays in Park only. | Car, Park, Net |
| WATCH-03 | Streaming in Firefox | Opens Netflix, Disney+, Max, Pluto TV and Tubi in Firefox, in Park only; out of Park the tab says "Video, games and browsers open in Park." and the site does not open. | Net, Park |
| WATCH-04 | Your own videos | Lists Jellyfin, VLC and mpv, which open in Park only; out of Park the tab says "Video, games and browsers open in Park." instead of opening them. | Any, Park (opening) |
| WATCH-05 | AI box card | Shows an AI box's screen over USB or Wi-Fi (see FA-05), with an AutoKit button if AutoKit is installed. | Any |

### 5.4 Car

| ID | Feature | What it does | Needs |
|---|---|---|---|
| CAR-01 | Health headline | Sums up the car's health in one line, such as "Everything looks good", "12 V battery is low" or "A tire is low". | Any |
| CAR-02 | 3D car with hotspots | Shows turning rings on each wheel; tap a hotspot for that part. The tires hotspot says "Check tires" whenever the car's own tire warning is on, even when pressures are shown too. | Any |
| CAR-03 | Windows and doors card | Shows the state of each window and door. | Car, Bridge |
| CAR-04 | Steering wheel card | On the Car tab's Controls page, with the vehicle-data bridge and in Park only: tap Adjust, then hold Up, Down, In or Out to move the steering wheel; it stops when you let go (one hold lasts 8 s at most). While a session runs, the car's left scroll wheel also moves it up and down (about a second per notch, 3 s at most) and the left pad moves it in or out while held, as the card says when Fisker's launcher is away; with Fisker's launcher installed those buttons are expected to go to it, so use the card's own buttons. Tap Done. It ends by itself after 60 seconds without use, when the car leaves Park or when you leave the page. The card says that so far only Up has been seen working in a car. | Car, Park, Bridge |
| CAR-05 | Health list | Lists the 12 V battery, gear ("Unknown" in grey when the gear is not read), car on or off, high-voltage % and temperature, tires, doors, the car-data source and Driftwood's version; with an OBD adapter or Driftwood hardware also battery power and odometer. The odometer follows the units setting, and tires read "–" when the car reports neither a warning nor pressures. | Any |
| CAR-06 | Climate card | Shows the climate strip's buttons (CS-03) on the centre screen. The buttons press the car's climate strip while Fisker's own bar is on it, and otherwise set the climate directly through the bridge; the card says "Fan: the car's buttons below the screen, or the Climate tab." | Car, Bridge |
| CAR-07 | Battery box | Shows a battery summary beside the 3D car. | Any |
| CAR-08 | Cameras card | Shows a Cameras card with an "Open cameras" button and the line "Left, right, surround and rear, at parking speed." between the Windows and doors card and the steering wheel card, once the car data bridge has cameras, and opens the live cameras page on the view used last (Left the first time). | Car, Bridge |
| CAR-09 | Live cameras page | A full-screen page over the current tab with Left, Surround, Right and Rear buttons that asks the car data bridge for the camera picture and, for the sides, the car for its side view, and shows it on a black page with a Close button. A view opens below 14 km/h with a tap under 10 s old and closes above 16 km/h; the page closes by itself in Reverse, when the gear or speed can't be read, when another tab opens or when the screen stops for 3 s. | Car, Bridge |
| CAR-10 | Camera test | Button on the live cameras page, in Park only: asks the car for the left view, waits a moment, reads which view the car shows and asks the bridge for one picture, then lists the answers on the page and in the Drive check log. It keeps no picture. | Car, Park, Bridge |

### 5.5 Battery

| ID | Feature | What it does | Needs |
|---|---|---|---|
| BATT-01 | Dashboard | Shows Ocean Live's BatteryBuddy dashboard, with layouts, skins, day and night themes ("Automatic" follows the map's day or night as well as the headlights), units, presets, trip reset and its own Settings button. A− and A+ resize it. It has its own background picture. Its app buttons open only what may open while driving (APPS-02), its Actions card has no "Hide dashboard" or "Exit" any more, and its climate screen fills the dashboard. | Any |
| BATT-06 | Dashboard media card and visualizer | The dashboard's own media card shows and controls whatever app is playing, a local MP3 file or an internet radio station (BATT-07). Its audio visualizer stays off until its button is tapped. | Any, Net (covers from the web) |
| BATT-07 | Dashboard internet radio | Streams a station chosen in the dashboard's media card from radio-browser.info (by top votes, genre or name). A stream that ends or drops is connected again by itself ("Reconnecting…", retried after 2, 5, 15 and 30 seconds, then "The station stopped. Tap play to try again"), and it pauses for a spoken direction or a call and resumes afterwards. | Any, Net |
| BATT-08 | Dashboard presets | Saves the skin, layout, cards and settings of the dashboard under a name (up to 16), loads one at start, and shares or receives them as text through any app that can share. A received preset is checked value by value ("This preset is damaged and could not be loaded."), and the shared text stays under 200,000 characters ("Too much to share at once. Tick fewer presets."). | Any |
| BATT-09 | Lower the music while a door is open | A setting of the dashboard that lowers the car's media volume to a chosen share (30 % to begin with) while a door, or the trunk by the car's own signal, is open, and puts it back 2 seconds after they close. The setting is hidden when no door reading exists. | Car, Bridge (the car's own door signal) |
| BATT-02 | Details | Shows the pack's cells, temperatures and health, the 12 V details, the odometer and the speed in the chosen units, and when the last reading came ("just now", then seconds, minutes, hours or days ago, refreshed every 5 seconds). | OBD |
| BATT-03 | History | Lists the trips and charging sessions Driftwood records itself (BG-05): this week's totals, and for each item its energy, efficiency, battery change, charging curve and cost. A trip's outside temperature follows the units setting. | Any |
| BATT-04 | 12 V battery guard | Grades the 12 V battery from its resting voltage and alerts you when it gets weak or critical. Readings dated in the future are ignored, and the guard rests while the Demo car is selected. | Car, Bridge or OBD |
| BATT-05 | Charging card | A card above the Dashboard, Details or History view that says whether the car is charging, plugged in or not plugged in, with the charging power, battery %, range and charge limit. More opens the Start/Stop charging button, the charge-limit −/+ row and the charge-rate row. | Any, Bridge (values), Park (controls) |

### 5.6 Charge

| ID | Feature | What it does | Needs |
|---|---|---|---|
| CHG-01 | Charger map and list | Shows chargers around the car on a map with distance rings and in a list, nearest first. DC fast chargers stand out. It asks OpenStreetMap for 25 km around the car; where 1 000 or more stations answer, it asks again for 10 km, then 5 km, and says "<n> found; some beyond 10 km are missing"; where 25 km holds fewer than 8 chargers, or no fast charger, it looks out to 50 km, then 80 km. | Net |
| CHG-02 | DC fast filter and Refresh | Shows only DC fast chargers: 40 kW or more with plug information, or a DC plug when the power is not listed. Refresh searches again. | Net |
| CHG-03 | Charger details | Shows the operator, address, points, access and hours, with Navigate and Copy address. Navigate opens the maps app in Park only and otherwise says why it did not open. | Net, Park (Navigate) |
| CHG-04 | Charger status | Shows which chargers are working, using a free Open Charge Map key. Set it in Settings → Chargers (SET-24). A status list older than 30 minutes that could not be refreshed is shown without its statuses, with "Live charger status isn't available right now.". | Net |
| CHG-05 | "Charging · from the car" card | Appears while the car is plugged in and charging. | Car, Bridge |

### 5.7 Route

| ID | Feature | What it does | Needs |
|---|---|---|---|
| ROUTE-01 | Destination | Takes a typed place, address or "lat, lon" (typing in Park only), or a pick from Favourites and Recent places. | Net, Park (typing) |
| ROUTE-02 | Trip plan | Shows battery on arrival, time, distance, numbered charging stops and a battery strip along the route. The charging stops come from 38 recognised fast-charging networks and Tesla Superchargers in Europe are not left out; they are looked for within 6 km of the route, and a site whose power is not listed is planned at 50 kW, with a note. Without a battery reading the OBD adapter's last reading is used, with a note; a plan built on incomplete saved charger data says that charger data is missing. | Net |
| ROUTE-03 | If the trip can't be done | Explains why and offers Find a fast charger. | Net |
| ROUTE-04 | Navigate, Favourites and Recent places | Opens your maps app. Star a Recent place to keep it as a favourite; the ✕ on a Recent row removes that place, and Clear recents (tapped twice within 5 seconds) empties the Recent list. | Any |
| ROUTE-05 | Learned consumption | Learns this car's consumption from your drives. | Any |

### 5.8 Navigate

| ID | Feature | What it does | Needs |
|---|---|---|---|
| NAV-01 | Search | Shows results with their distance, marks far-away ones, and shows two points for one address side by side. | Net, Sign-in, Park (typing) |
| NAV-02 | Fastest or Eco | Previews the route with both choices. Eco keeps to a lower top speed and is offered only when it takes at most 10 minutes, or 20 % of the fastest time, longer; the Eco card is left out when its route is slow to arrive. | Net, Sign-in |
| NAV-03 | Arrival battery and charging stops | Warns when you would arrive below your reserve, and adds charging stops to the route as stops, chosen with the same network list as the Route tab (ROUTE-02). | Net, Sign-in |
| NAV-04 | Turn-by-turn | Shows a map with a next-turn banner, lanes, speed limit and arrival strip, and keeps guiding when you leave the tab. Lists the upcoming turns if the map can't start or its style can't be downloaded. Reroutes are spaced further apart when the car keeps missing the route; in English, arriving at a charging stop is announced as "You will arrive at your charging stop.". | Net, Sign-in |
| NAV-05 | Map colours | Paints the map in your theme's colours: Auto, Day or Night. Set it in Settings → Map (SET-28). | Any |
| NAV-06 | Trips from the phone | Starts guiding a trip sent to your Ocean Live account from your phone: the car picks it up by itself, switches to the Navigate tab, says where it is going and routes from where you are, with the phone's charging stops as fixed stops. A 15-second "New trip from your phone" pill with Undo puts the previous trip back as it was. When the route cannot be planned, the car keeps trying for up to 10 minutes and says so. The switch is Settings → Copilot → "Trips from your phone". | Car, Net, Sign-in |
| NAV-07 | Map keeps trying | When the map's style cannot be downloaded, shows a style kept from the last 24 hours after 3 s if there is one, keeps the turn list meanwhile, and retries the map by itself after 10 s, 20 s, 40 s, 80 s, 160 s and then every 5 minutes once the network is back; "Try the map again" retries at once. | Net, Sign-in |
| NAV-08 | Location card before sign-in | Signed out, the Navigate tab shows under its sign-in card a location card when Driftwood has no location access ("Allow location") or location is off ("Turn on location"). | Any |

### 5.9 Climate

| ID | Feature | What it does | Needs |
|---|---|---|---|
| CLIM-01 | Climate tiles | Shows tiles for A/C, front defrost, rear defrost, link, passenger unlink and mute. | Car, Bridge |
| CLIM-02 | Full climate controls | Controls fan, A/C, AUTO, recirculation, MAX A/C, defrosts, wheel heat, seat heat and airflow, and reads their state back. When MAX A/C ends and the fan was off before, it is set to level 1 ("the fan was off: now at 1"); an unread seat-heat level shows "–". | Car, Bridge |
| CLIM-03 | Dog Mode entry | Starts Dog Mode (see FA-01); while camping mode is running the tile answers "Camping mode is on. End it first". | Car, Park |

### 5.10 Apps

| ID | Feature | What it does | Needs |
|---|---|---|---|
| APPS-01 | App grid | Lists every installed app, sorted by name, with search in Park. While driving, video apps, games, photo viewers and browsers are dimmed and the header says "Video, games and browsers open in Park." An app that cannot be started answers "Couldn't open <App>.". | Any |
| APPS-02 | What opens while driving | Decides which installed apps open while the car is not in Park: video apps, games, photo viewers and web browsers wait for Park; every other app opens at any speed. Ocean Live apps, Google Maps, Waze, OsmAnd, Spotify, YouTube Music, Pandora, Pocket Casts, ABRP, NewPipe, CoastPlay and AutoKit always open. Park counts only when the car itself reports gear P. The Apps grid, the Store's Open button, Watch, Send to car and the Battery tab's dashboard ask this rule once more at the tap and answer "Video, games and browsers open in Park." or, when the gear is not read, "Video, games and browsers open in Park. Driftwood can't read the car's gear now, so it can't tell the car is parked." | Any |
| APPS-03 | Send to car | Opens Send to car (see FA-03). | Any |
| APPS-04 | Shortcut list | Lists, below the app grid: Help (SH-56), Look, Driving, Driver display (subtitled "Driftwood's directions" on the car and "Directions and gauges" elsewhere), Profiles, Voice, Updates, Send to car (FA-03) and All settings, under a Driftwood Store card. When the Store tab is switched off in Settings → Dock tabs (SET-20), a card "Store is hidden" / "Tap to show" takes the Store card's place; a tap switches the Store tab on again. | Any |

### 5.11 Store

| ID | Feature | What it does | Needs |
|---|---|---|---|
| STORE-01 | Your library, Browse, Updates | Offers a small store of open-source apps that run on the car, with search and categories, and Your library, the apps Ocean Live chose for this car. The store list is kept for a day and shown at once from that copy while it is refreshed; Updates lists each app once, at its newest version. | Net |
| STORE-02 | Install | Runs installs one at a time, always through Android's install screen, and only over https links. Before Android's screen opens, Driftwood checks that the download is the app the row named and, when the list gives its checksum, that the file's checksum matches; a wrong file is deleted and the row says why (Retry downloads it again). | Net, Park |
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
| ROAD-01 | Road view | Shows lanes, vehicles with brake lights, road works and your cruise gap, as driver assist reports them, with every object's position refreshed four times a second; when the only objects around are standing beside the road, the page says "Only objects beside the road right now". The vehicle ahead is labelled with its distance and closing speed in the units set in Settings (feet rounded to ten and mph with Miles). Read only. | Car, Bridge |
| ROAD-02 | Raw values and recording | Shows raw values and records three minutes when you long-press the title. | Car, Bridge |

## 6. Settings

Each row is one settings group, in the order the groups appear. Car-only groups are hidden on other devices. On Driftwood hardware three more groups appear at the top: Screen, Driftwood link and This Driftwood (HW-06).

| ID | Feature | What it does | Needs |
|---|---|---|---|
| SET-00 | Help | Opens the built-in guide (SH-56). | Any |
| SET-02 | Car data → Source | Sets the car-data source (this car's head unit, an OBD adapter, or Demo car), the battery variant and the adapter. "Find adapters" stops by itself after a minute ("Stopped looking after a minute. Tap Find adapters to look again."), and an adapter that fails to answer three questions in a row is hung up on ("The adapter stopped answering."). | Any |
| SET-41 | OBD survey and its report | With an OBD adapter connected and the car in Park, lists the car's control units ("Find modules (read-only)") and reads chosen ranges of values from them ("Survey values (read-only, parked)"); "Send survey report" uploads the result to Ocean Live, where only the developer can read it. The screen says what the report carries (the raw values, the control units' names and the Driftwood version) and what is taken out first: the VIN, serial numbers and keys, which Driftwood never reads. | OBD, Park (to run it), Net (to send the report) |
| SET-01 | Demo mode | Not a group of its own: pick Demo car inside Car data (SET-02). Shows sample car data on the screens. On a car, the Demo car's Park does not count as Park, so Park-only things stay closed; only on an Android emulator it does. | Any |
| SET-35 | Fault code descriptions | Looks up fault codes: module, likely causes, what to do. Sits between Car data and Driver display in the list. | Car, Net |
| SET-03 | Driver display | Sets Show on driver display, which screen, units, warning lights and turn-by-turn rows (see DD-01 to DD-09). On the car's screen the group is always the car's own driver display one: its directions switch, the units, and a "Google Maps and Waze" row whose Allow keeps Driftwood's voice quiet while those apps guide. Elsewhere the group is listed only with Driftwood hardware, a connected driver display or Demo. The units start from the same country default as the Route planner (SET-29). | Any |
| SET-04 | Driftwood while driving | Offers: keep Driftwood on screen in Drive; on top in every gear; open Driftwood instead of Fisker's home; free memory at start (once per boot, after the gear is known and only in Park; never the apps picked in Start with the car); open FiPilot's speed warning at start (once per boot, in Park, after the climate setting when both are on); set climate to Auto at start (teach it first; when another of these screen automations is still busy, it waits up to 60 s and tries again); Driftwood climate strip (CS-01). | Car |
| SET-05 | Start with the car | Picks apps to open when the car starts. Away from Park, they wait until Driftwood's list of app kinds is loaded, for up to 30 s. | Car |
| SET-06 | Close apps in the background | Closes background apps after a delay (10 s, 30 s or 2 min), with a never-close list and an option to keep apps that are playing or navigating. Off by default. | Car |
| SET-07 | Automatic heated seats | Turns on heating once per car start when the outside temperature is below a set value. Off to begin with; the threshold is 10 °C / 50 °F to begin with. Settings: driver level, passenger seat, steering wheel, step-down over 30 minutes. The threshold is shown and stepped in Fahrenheit only where the car's country uses Fahrenheit. | Car, Bridge |
| SET-36 | Camping mode | For resting or sleeping in the parked car: set the battery minimum (20 % to begin with, 10 % at the lowest) and the time limit (10 h to begin with, 24 h at most), switch Screen off, Quiet, Lights off, Keep fresh air and a Dry mode length (Screen off and Keep fresh air are on to begin with, the others off), read and agree to the terms once, then tap "Start camping mode". Driftwood asks for climate AUTO once and, as chosen, mutes the car, switches the lights off, keeps fresh air coming and runs the A/C against fogged windows; it keeps its screen awake and watches the battery until the mode ends by itself (BG-16) or with "Turn camping mode off". Without the vehicle-data bridge only a limited mode starts: the screen goes dark and Driftwood falls silent, nothing else. | Car, Park, Bridge (climate, lights and sounds) |
| SET-08 | Car buttons | Lets Driftwood use the car's steering-wheel controls (BTN-01 to BTN-07): the rockers, the pads, the Home key and the "floating buttons" beside the wheel. Learn a mapping, keys over other apps, held and flipped variants, and a "Keys over AutoKit" switch (on by default) that lets Driftwood keep the car's keys while AutoKit is in front. The status line under the first switch says whether the buttons are listened for, left to Fisker's launcher, paused or off. Also holds Button lights, Ambient lighting and Screen at start. | Car |
| SET-09 | Fisker's launcher | Removes Fisker's launcher, so only Driftwood is left, or brings it back. Reversible. Below the button, shows the two shell commands to run yourself, each with a Copy button. The status line can also read "Fisker's launcher: disabled (Android's app settings can enable it)", without a button: Fisker's app is then switched off in Android's own app settings. While the launcher is disabled, removed or uninstalled, Driftwood's dock offers no Fisker-backed shortcuts (SH-22) and the car's buttons act by default (BTN-05). | Car, Park, Bridge |
| SET-10 | Charging | Sets the charge rate (8, 16 or 32 A) and the charge limit (50–100 %), and starts or stops charging. "Plugged in" is judged from the charge-cable code or the charge-plug lamp. The line under "Charge rate" and under "Charge limit" gives the result of a press, and gives way to the reason the buttons are off when that reason changes. | Car, Park, Bridge |
| SET-11 | Tires | Shows the four tire warning lamps ("Off" or "On (n)") and the calibration state ("Calibration: code N (before: code M)"), and resets tire pressures, which starts the car's calibration; the reset is confirmed with "Calibration started" when the car's calibration code changes within 5 s. | Car, Bridge (values), Park (reset) |
| SET-12 | ABRP live data | Sends the car's battery %, range, speed, power, charging state, odometer and temperatures to A Better Routeplanner while "Send live data" is on; "Send the position too" adds where the car is (off for a new link; on for a car that used the link before). | Net |
| SET-13 | Profiles | Adds, renames and manages drivers; links them to an Ocean Live account, where a linked profile is saved and follows the driver to another Ocean; holds car climate profiles and the key fob (IN-03). The delete button of a driver card asks for a second tap and gives up after 5 seconds. Signing the copilot out signs out at once the profiles that used its account; signing in again to the same account keeps the changes made on this car. Every linked profile with unsaved changes is saved 15 seconds after a change and again after each 10-minute check. | Any, Sign-in (to link), Net (to sync) |
| SET-14 | Theme | Offers 13 dark looks in two rows (Classic and Fun), applied at once, and ends with the Galaxy theme block (SET-37). While the Galaxy is showing, "✓ In use" stays on the look you chose. | Any |
| SET-37 | Galaxy theme (inside Theme) | Puts the whole look into deep space with a ringed planet, stars and glowing blue, green and red accents. Off, On, or Only on May 4 (the default): on for May 4, your own look back on May 5; picking a look while it shows turns it off for the day. Comes with a light-blue rim on Driftwood's climate strip (CS-01), a blade-shaped light bar on the driver display (DD-03) and, in Park with Motion effects on (SET-15), drifting stars and a streak when you change tabs. | Any |
| SET-15 | Motion effects | Controls the moving background and animations. With the Galaxy theme on, the drifting stars and the streak on a tab change also wait for Park. | Any |
| SET-16 | Road view | Controls the Road card on Home (HOME-08). | Car, Bridge |
| SET-17 | Quick settings | Controls the swipe, showing over other apps, and notes (see SH-39). | Any |
| SET-26 | Wi-Fi | Joins a hotspot or home Wi-Fi (switch Wi-Fi on, pick the network, type the password, tap Connect), and holds a button that opens Android's Wi-Fi settings. The status line says "Checking…" until the first reading and "Switching on…" or "Switching off…" while the radio changes. After Connect, Driftwood waits up to 20 seconds and says "Connected to <network>." or "Couldn't join <network>. Check the password and try again." An open network with the name of a saved one asks for a second Connect, and an open and a secured network with the same name are two rows. | Car |
| SET-39 | Media | A group with one switch, "Look up cover art online" (on by default), that lets Driftwood fetch the cover of a song that has no picture of its own from Apple's public music search (iTunes) with the song's artist and title. | Any, Net |
| SET-40 | Show on the car's screen (AI box) | On an AI box only: shows the box's picture on the car's screen over the local Wi-Fi ("Only on your own Wi-Fi: the picture isn't encrypted."), asks Allow or Block for each car that wants to see and control the box, and offers Start / Stop and the touch-service button; when the cast stops, it says why. | Any |
| SET-18 | Driving side | Sets left- or right-hand drive (SH-14). | Any |
| SET-19 | Dock position | Moves the dock with a slider (SH-13). | Car |
| SET-20 | Dock tabs | Shows one switch per tab (SH-12). | Any |
| SET-21 | Dock shortcuts | Picks up to four shortcuts and holds "Climate strip on the dock too" (see SH-20 to SH-24). | Any |
| SET-22 | 12 V battery | Turns 12 V alerts on or off. | Car |
| SET-23 | Trips | Sets the price per kWh and clears the trip history. | Any |
| SET-24 | Chargers | Holds the Open Charge Map key (CHG-04). | Net |
| SET-25 | Voice | Sets up voice (see section 7): Voice commands, the voice model (about 40 MB), the microphone test, Speak replies, Pause music while listening, Natural voice (online), Listen for "Hey Nova" and the list of commands. Off by default except Speak replies, Natural voice and Pause music. | Any |
| SET-27 | Copilot | Sets up the copilot (see section 8): the switch "Use the copilot", the privacy texts, the e-mail-code sign-in (while parked) and, once signed in, the account line, the switch "Trips from your phone" (NAV-06, on by default) and Sign out. | Sign-in |
| SET-28 | Map | Sets the map colours: Auto, Day or Night (NAV-05). | Any |
| SET-29 | Route planner | Sets "Arrive with at least", "Reach each stop with", "Chargers to plan with", consumption and units. The units apply to all of Driftwood and the voice replies; until you choose, they follow the head unit's country: Miles in the United States, the United Kingdom and the other mile countries, Kilometres everywhere else. Temperatures are in Fahrenheit only in a Fahrenheit country (the United States and a few others), and otherwise in Celsius, whatever the units. | Any |
| SET-30 | Updates | Offers "Install updates by themselves", beta updates, the CoastPlay switches with "Install CoastPlay now" (CoastPlay's builds come from fiskercharm.com, CoastPlay's own site), a Status line that says what the updater last answered (for example "CoastPlay wasn't downloaded: not enough free space in the car"), and "Check for updates now". | Any |
| SET-31 | About | Shows the version ("Driftwood app 2.3.1 (build 53)") and credits, and holds Show the tour again (GS-02), Drive check (SET-32) and Developer options. Switching Developer options on starts the remote-access channels that are switched on in Developer tools (and the test dashcam); switching it off ends them all. While it is on and one of them is open, a warning line under the switch names what is open ("On now, giving a computer or Ocean Live access to this car's ADB: …"). | Any |
| SET-32 | Drive check | Checks that driving features are set up, with Send report. Its third check is "Keep Driftwood on screen in Drive" (hint: Settings, Driftwood while driving), and "Gear reading" reads "none yet" when the gear is unknown. Under the buttons it says what Send report sends to Ocean Live: the checks, up to 120 lines of the recent screen changes (the newest 40 are on the page) with the names of the apps opened, the times, the gear, the speed and any remote diagnostics commands, and the Driftwood and Android versions and screen model; no VIN, location or account data. Its "Recent screen changes" list also shows which gear source Driftwood uses, every gated write, the software-update flag, an AutoKit come-back (BG-15), when driving became confirmed, CoastPlay after Reverse, the floating buttons being put back, the climate strip and the remote diagnostics commands. | Car |
| SET-33 | Dashcam (test) | Turns recording on or off and sets where to record (the car's storage or a USB stick), clip length, space for the loop and camera. The loop in the car's storage is cleared once recording to the USB stick has really started. Deletes saved clips, and with "Delete the loop (<N> MB)" the unsaved clips of the loop in the car's storage with one tap. Switching Developer options off stops the dashcam; while loop clips are still stored, a group of the same name remains after About with that button. | Dev, Cam |
| SET-34 | Developer tools | Opens the developer tools (see section 14). | Dev |

## 7. Voice

Open from Settings → Voice (SET-25) or the mic button (SH-04, SH-41).

| ID | Feature | What it does | Needs |
|---|---|---|---|
| VC-01 | Voice commands | Recognises commands on the car: tap the mic and speak. Needs a one-time download of the voice model (about 40 MB). If the model will not load twice, Driftwood says so and offers the download again; spoken replies survive a failed or silent offline speech engine and wait for a navigation prompt to end. | Net (model download) |
| VC-02 | Screens | Opens screens: "Open media", "Show the battery", "Go to settings", or a tab's name, including "navigation", "map", "navigate" or "nav" for the Navigate tab (the maps app where that tab does not exist). A tab that does not exist on this device answers "<Tab> isn't available on this screen.". | Any |
| VC-03 | Apps | Opens apps: "Open Spotify", or an app's name. Video apps, games and browsers open in Park only, and Driftwood answers "Video, games and browsers open in Park." | Any |
| VC-04 | Music | Controls music: play, pause, next, previous, louder, quieter. | Any |
| VC-05 | Charging | Finds chargers: find a charger, nearest fast charger, navigate to the nearest charger. The nearest one is chosen from the car's position and must fit the car; when none does, Driftwood says "I didn't find a charger nearby that fits the car." or "There's no fast charger nearby that fits the car. Say \"find a charger\" to see all of them.". | Any, Net |
| VC-06 | Questions | Answers questions about battery, charging, range, 12 V and outside temperature. A question about the temperature "in here", "in the car" or "in this car" is not answered with the outside temperature. | Car |
| VC-07 | Other | Handles "What can I say?", "Help" and "Cancel". | Any |
| VC-08 | Navigation | Controls navigation: "Stop navigation", "Mute directions", "Unmute directions". | Sign-in |
| VC-09 | "Hey Nova" | Starts a command without touching the mic. Listens only while the screen is on, on the car, and nothing it hears is sent; what you say after it is handled like a tap on the mic (with the copilot on, anything that is not a clear command goes to Ocean Live). Off by default. | Any |
| VC-10 | Natural voice | Replies in a natural voice from Ocean Live's server while the copilot is switched on and signed in; otherwise Driftwood uses its offline voice. A clip that breaks off is discarded and the offline voice finishes the reply; clips are cleared when the copilot is switched off or you sign out, and deleted after 30 days without use. | Sign-in, Net |
| VC-11 | Pause music while listening | Pauses music while the mic is open, then resumes only what it paused. | Any |
| VC-12 | Test microphone | Checks how Driftwood opens the car's microphone; "Grant it" gives the permission. | Car |

## 8. The copilot

Open from Settings → Copilot (SET-27), the copilot card on Home (HOME-05), or by voice.

| ID | Feature | What it does | Needs |
|---|---|---|---|
| CP-01 | Turn on and sign in | Turns on the copilot. You sign in with a code sent by email; Ocean Live receives a hashed device id with the code, not the car's library id. Sign out tells Ocean Live's server and forgets the account; when the server cannot be reached it says so, and that sign-in stays valid there until it runs out. | Sign-in, Park (sign-in) |
| CP-02 | Ask in your own words | Answers questions about battery, range, 12 V, trips (including the latest drive), chargers (near, on the way, with coffee or restrooms, or near the destination of the trip under way) and weather (around the car, along the way or at that destination). Distances from the car are rounded. When Ocean Live refuses, it says whether the copilot is unavailable or the conversation got too long. | Sign-in, Net |
| CP-03 | Plan and start a trip | Plans a route with charging stops and starts navigation, with the same charging-stop list as the Route tab (ROUTE-02). It navigates only to a charger or stop from this conversation that you named or picked by number, or to a place you said. | Sign-in, Net |
| CP-04 | Follow-up | Takes a follow-up question within about 90 seconds. A daily limit applies, and a conversation that grew too long is ended with "That conversation got long. Ask me again from the start.". | Sign-in, Net |
| CP-05 | Fallback | Answers with the closest voice command when Ocean Live can't be reached. | Any |

## 9. Outside the menus

### 9.1 Car buttons

| ID | Feature | What it does | Needs |
|---|---|---|---|
| BTN-01 | Steering-wheel rockers | Sets driver temperature, passenger temperature, fan and volume up or down; the flash after a temperature press shows the new value with its unit (HI, LO or the degree where the car's country uses Fahrenheit). | Car, Bridge |
| BTN-02 | Steering-wheel pads and Home key | Uses the left and right pads (four directions) and the Home key, each with a short and a long press. | Car |
| BTN-03 | Choose what each button does | Assigns an action to each button in Settings → Car buttons (SET-08): volume, next or previous track, play or pause, Home, driver or passenger warmer or cooler, fan, rotate the screen, or nothing. | Car |
| BTN-04 | Volume roller and scroll wheel | Keeps the volume roller and scroll wheel working while another app other than AutoKit is in front. Over AutoKit they work only through "Keys over AutoKit" (BTN-07), when its switch is on. | Car |
| BTN-05 | Left to Fisker by default | Leaves the buttons to Fisker: until you change the "Use the car's buttons" setting (SET-08), they act only when Fisker's launcher is removed, uninstalled or disabled. | Car |
| BTN-06 | Taken while adjusting | While the Steering wheel card is adjusting (CAR-04), Driftwood takes the left scroll wheel and the left pad itself: scroll up or down moves the wheel for about a second per notch (3 s at most), the left pad moves it in or out while held, pressing the scroll wheel stops it at once, and the left pad's car buttons are not fired. It works even with "Use the car's buttons" off. | Car |
| BTN-07 | Keys over AutoKit | Keeps the car's keys working while AutoKit is in front: Driftwood holds the key focus with an invisible window, so the volume roller and every key with an action (the defaults included) act in Driftwood, media next, previous and play or pause still go to the app that plays (CarPlay), Back and every touch go to AutoKit, and any other key is dropped. On by default; no window in Reverse or while Driftwood's drive screen shows. Switch it in Settings → Car buttons (SET-08). | Car |

### 9.2 Other entry points

| ID | Feature | What it does | Needs |
|---|---|---|---|
| IN-01 | Hold a floating button | Opens Fisker's own screen (see SH-40), which stays until you open Driftwood again. | Car |
| IN-02 | Car start | Opens Driftwood, closes background apps, sets climate to Auto and opens FiPilot's page when the car starts (see SET-04 to SET-06). | Car |
| IN-03 | Key fob | Switches driver, seat heating or climate profile when a profile is linked to a key fob (SET-13). | Car |
| IN-04 | Plugging in a phone | Sends an iPhone to CoastPlay (INT-01) for wired CarPlay. An Android phone stays in file transfer. | Car |
| IN-05 | Notifications | Shows the dashcam's "Save last minute" and Stop (BG-06), "Update ready – tap to install" and, on an AI box, the notice "Showing on the car's screen" and the question "Show and control this box?" with Allow and Block when a car asks to see the box. | Any |

## 10. Full-screen activities

The **Where** column shows where each activity opens from.

| ID | Feature | What it does | Where | Needs |
|---|---|---|---|---|
| FA-01 | Dog Mode | Shows a full-screen notice for a pet in a parked car: set and outside temperature, climate state, battery, and time left alone. Warns if the climate is off or can't be checked, the battery is low, or the gear reading went missing (Dog Mode ends if it stays missing for 90 seconds; leaving Park still ends it at once). Cannot start while camping mode is running ("Camping mode is on. End it first"). | Climate tab (CLIM-03) | Car, Park |
| FA-02 | Prime Video | Shows Amazon's site full screen with no address bar. Pauses and hides outside Park, pauses the film while another app holds the audio, keeps only Amazon's pages even through redirects, and closes with "Prime Video stopped. Open it again." if its web engine dies. | Watch tab (WATCH-02), Store tab (STORE-04) | Car, Park, Net |
| FA-03 | Send to car | Gets files from your phone into the car's Downloads folder when you scan the code shown on the screen. On the same Wi-Fi, files come straight from the phone (up to 10 files, 500 MB each, for 15 minutes, for one phone per code; the link is not encrypted). Through the internet, a link brings one file (FA-07). Received files are listed with Open, Install and Delete; installing an app, and opening a photo, film or web page, waits for Park. | Apps tab (APPS-03), quick settings (SH-37) | Any, Park (installing, and opening photos, films and web pages) |
| FA-04 | Driftwood Link (screen sharing) | Shows an AI box's screen on the car over a Wi-Fi that car and box share, and passes the driver's touches back. The box asks Allow or Block for each car that wants to see and control it; the car lets the driver pick the box, remembers the choice and reconnects by itself when the box drops. | Watch tab, AI box card (WATCH-05) | Car, Park |
| FA-05 | AI box mirroring | Shows and controls an Android AI box plugged into the car's USB port with USB debugging on; the page closes when it is left and opens again when the box is plugged in again. | Watch tab (WATCH-05) | Car, Park |
| FA-06 | Stream test | Plays a test video stream sent by a test server on a computer, times each tap to the changed picture, and uploads the result with Stop and upload. In Park only. | Dev, Park |
| FA-07 | Send to car through the internet | Get a link for a phone that is not on the car's Wi-Fi: one file of up to 200 MB, kept on Ocean Live's server only until the car has it, for a link that lives 30 minutes. The car checks for waiting files every 5 seconds while Send to car is open and every minute for 30 minutes after it closes; a new link ends the previous one when no file came through it. | Any, Net |

## 11. Other apps

| ID | Feature | What it does | Needs |
|---|---|---|---|
| INT-01 | CoastPlay | Runs CarPlay and Android Auto as a separate app. Driftwood installs and updates it (its permissions are granted once per install, without forcing "draw over other apps" back on), offers its builds from fiskercharm.com, and the Swap button (SH-42) switches to a CoastPlay signed by its maintainer. | Car, Net |
| INT-02 | Maps apps | Works with Organic Maps, OsmAnd, Google Maps, Waze and ABRP; all five open while driving. Driftwood reads Google Maps' and Waze's directions for the driver display (DD-04). | Any |
| INT-03 | Music and video apps | Works with Spotify, YouTube Music, Pandora, Pocket Casts and TuneIn; NewPipe, NewPipe Legacy, Tubular, NewPipe Enhance, SmartTube, GrayJay, LibreTube and Xtra; Jellyfin, VLC and mpv. Video apps wait for Park; NewPipe opens while driving. | Any |
| INT-04 | Firefox | Runs streaming sites (WATCH-03) and the Prime Video web app (WATCH-02). | Any |
| INT-05 | Voice for map apps | Installs the free eSpeak voice so map apps can speak. | Car, Net |
| INT-06 | Ocean Live account | Links profiles (SET-13), the copilot (section 8), the natural voice (VC-10) and trips sent from your phone (NAV-06) to your Ocean Live account. Signing the copilot out also signs out the profiles that used its account and forgets the address on this car. | Sign-in |
| INT-07 | AutoKit | Opens the AutoKit CarPlay app at any time, like CoastPlay: never dimmed in Apps, never refused by voice, a dock shortcut or Start with the car, and never covered by the drive screen (BG-12). When the car's own driving lock or Fisker's home hides AutoKit as the car leaves Park, Driftwood brings it back in front (BG-15); with "Keys over AutoKit" on, the car's keys keep working over it (BTN-07). | Any |

## 12. Driftwood hardware

Covers Harbor, Flare, Quasar and Buoy.

| ID | Feature | What it does | Needs |
|---|---|---|---|
| HW-01 | Screen takeover | Puts Driftwood's picture on the car's display through a video card. DIP switch 4 turns it off; Reverse always shows the car's camera. | HW |
| HW-02 | Supervisor link | Keeps a serial link with heartbeats, power state and shutdown. The link counts as lost only after 5 seconds without a frame, and the heartbeats pause while the Box's firmware chip boots. | HW |
| HW-03 | Firmware updates | Updates the supervisor, video card and nRF9151 firmware from Settings → Updates (SET-30) in Park; a failed flash is tried again after 5, 15 and 30 minutes and then about 1 hour, and an offered version that is not newer is ignored. | HW, Net |
| HW-04 | nRF9151 radio | Provides LTE and GNSS, the paired phones and a bootloader. Phone keys and revocations are sent to the radio with an acknowledgement and retried (a key at most three times), and a Box left in its bootloader is asked to run its firmware again. | HW |
| HW-05 | Status tab | Shows the hardware's status (see STAT-01 to STAT-05). | HW |
| HW-06 | Hardware settings | Adds the Settings groups Screen, Driftwood link and This Driftwood: show Driftwood when the car starts, serial port, product. | HW |
| HW-07 | Phones | Handles remote commands for phones through Driftwood Harbor. "Pair a phone" shows a code for the Ocean Live app, then the phone's name and a check code to compare before Approve or Refuse; "Unpair all phones" asks for a second tap within 5 seconds, then says whether the Harbor answered. | HW |
| HW-08 | Developer access | Handles check-in and a lease for developer hardware. | HW, Net |

## 13. Background behaviour

| ID | Feature | What it does | Needs |
|---|---|---|---|
| BG-01 | Reading the car | Reads the gear from the car's gear signal through the vehicle-data bridge when that reading is fresh and valid, otherwise from the car service or the car's own log; speed and ignition from the car service; battery, range and cruise values from the car's own messages. The reading is dropped 5 s after the car service stops answering. Other sources: an OBD adapter, Driftwood hardware, or Demo (the real car is still read behind Demo, so Reverse is noticed). | Car, Bridge (gear signal) |
| BG-02 | Setting itself up | Asks at start for the permissions Driftwood needs, first through the vehicle-data bridge when it is installed, otherwise through the car's ADB; restarts Driftwood for them only once they were really granted, and only when it is safe to restart. Turns on its own services and loads the list of app kinds (APPS-02) in the background. On the car, every start of the link service also restores the side-camera state (BG-19), reloads the software-update baseline (BG-18) and checks how camping mode ended. | Car |
| BG-03 | Self-update | Checks for updates about every 6 hours, downloads only when the car has room for the file (twice its size plus 50 MB), and installs in Park through Android's install screen; a failed or vanished download, or an install that cannot start, says why on the card. | Net |
| BG-04 | Live data | Reads values for the screens several at a time. The Battery tab's Charging card (BATT-05) reads the charging state about every 2 s while the tab is on screen. The "Charge cable" reading shows "Plugged in" when the car's charger-connected lamp is on, even if the cable code says not plugged in. | Car, Bridge |
| BG-05 | Trip and charge history | Records trips and charging sessions for Battery → History (BATT-03). A trip or a charge in progress keeps its times when the car's clock is corrected, a charge whose energy is estimated from the battery percentage uses the battery chosen in Car data, the car's own "charging" flag does not split a drive, and a history file that could not be saved is saved again a minute later. | Any |
| BG-06 | Dashcam loop recording | Records 1–5 minute clips while in Drive, with "Save last minute" (see SET-33). Reopens the camera when no picture has arrived for 10 seconds, and keeps the chosen loop size on a USB stick during one recording session. | Cam |
| BG-07 | Automatic heated seats | Runs the automatic heated seats (see SET-07). | Car, Bridge |
| BG-08 | Start automations | Runs the start automations (see SET-04 and SET-05). | Car |
| BG-09 | Closing background apps | Closes background apps (see SET-06). | Car |
| BG-10 | Remote diagnostics | Lets Ocean Live run checks on this car, if you opt in from Developer tools with Developer options on: for 4 hours from the moment it is switched on, with a toast when it starts, for every command and when it ends. It covers the camera probe (which keeps no picture of the camera), car-data reads and, only with the switch "Let it change car settings, too" on, car-data writes; shell commands through the car's ADB run only in Park, and commands queued more than 10 minutes ago are refused. Each command is shown as a toast and written to the Drive check log; remote reads hide the private properties. | Dev, Car, Net, Park (shell commands) |
| BG-11 | Reports | Uploads car probe and performance reports when you choose Upload (see DEV-04 and DEV-06). | Net |
| BG-12 | Drive cover | Puts Driftwood's drive screen over a video app, game, photo viewer or browser that is in front once the car is known to be driving. Audio keeps playing. Never in Reverse, never over AutoKit, CoastPlay or the always-allowed apps. In the safe start after repeated crashes, a plain black screen with the words "Covered while driving" does the same job; it goes away in Park, in Reverse, or 10 seconds after driving was last confirmed. | Car |
| BG-13 | Phone-trip check | Checks Ocean Live every 10 to 30 seconds for a trip sent from your phone (NAV-06) while you are signed in, online and the screen is on, and waits longer after a refusal. Sends nothing when signed out. Settings → Copilot → "Trips from your phone" turns it off. | Car, Net, Sign-in |
| BG-14 | One main screen | Keeps one copy of Driftwood's main screen: when Driftwood opens, any other Android task that is a plain copy of that screen is closed, and a request to open Driftwood (floating Home button, start with the car, coming back after a drive) brings the existing screen to the front. | Any |
| BG-15 | AutoKit comes back | Brings AutoKit back in front when the car's own screens hide it without the owner asking: the car's driving lock, Fisker's home, or Driftwood's own screen coming up by itself. Relaunches AutoKit 0.6 s after the cover, once the car is out of Park and not in Reverse. Gives up if the car is still in Park 1.5 s after the cover, after 2 minutes, or when the owner opens another app or taps a floating button or a Back key; two attempts are at least 15 s apart. No setting; the only trace is the Drive check log (SET-32). | Car |
| BG-16 | Camping mode guard | While camping mode (SET-36) runs, checks the gear every second and the battery, the 12 V battery, the power mode and the bridge every 5 seconds, and ends the mode when the car leaves Park (or the gear is unknown for 10 s), the power mode says it is powering down, the time limit is over, the battery is below the minimum or the 12 V below 12.0 V on two readings, the battery reading or the bridge is missing for two readings, or its own check fails; then the owner is told why. Nothing is sent to Ocean Live. | Car, Park, Bridge |
| BG-17 | Putting the car's settings back | After camping mode ends, or after Driftwood restarts with a pending restore, writes the mute state, chime and alert volumes, interior lamp timer and ambient lighting that camping mode changed back to the car, reads each one back and keeps trying every 5 s (after 12 passes every 60 s) until everything is back; a setting the owner changed in the meantime is left alone, and after the third failed pass the owner is told once: "Not back to normal yet: …". The climate, the A/C of Dry mode and fresh air are left as they are. | Car, Bridge |
| BG-18 | No car writes during a software update | Refuses every write to the car through the vehicle-data bridge (climate buttons and temperatures, volume, backlight, ambient lighting, charge rate and limit, Start/Stop charging, tire reset, steering-column adjustment, the camera views and the developer Set) while the car reports that a software update is being installed, and answers "refused: the car is installing a software update". Reads go on. | Car, Bridge |
| BG-26 | Room for the download | Before it downloads an update (the Driftwood app, CoastPlay, or firmware for a Driftwood Box) or a CoastPlay beta build, Driftwood checks that the storage has twice the file's size plus 50 MB free; without it nothing is downloaded and the card says "Not downloaded: not enough free space in the car (it needs about <N.N> MB)" with Retry. | Any, Net |
| BG-19 | Side camera closes itself | Closes a left or right camera view that Driftwood opened as soon as its rule is broken: a view opened with a dock shortcut (SH-23) when the car leaves Park or exceeds 16 km/h; a view opened on the live cameras page (CAR-09) when the car reverses, exceeds 16 km/h or the gear or speed can't be read. Retries every 2 s for about two minutes and then every 30 s, finishes a cancel that was left half-done, and closes a view that was still open before Driftwood restarted. No setting and no toast; the Drive check log (SET-32) shows the reason. | Car, Bridge |
| BG-20 | Map style list request | Asks Ocean Live which map styles it offers when the signed-in Navigate tab loads its map, at most once every 10 minutes and not again within a minute of a failure; the request carries the car's last known position rounded to a whole degree (nothing is sent signed out, offline or without a recent fix). | Net, Sign-in |
| BG-21 | Steering-wheel stop after a restart | When the stop of a steering-wheel adjustment (CAR-04) could not be sent, keeps trying to send it: every second for a minute, every 5 seconds for ten minutes, then every minute until the car takes it; after a Driftwood restart it is sent first, twice. The Steering wheel card then says "The car took the stop". | Car, Bridge |
| BG-22 | Identifiers removed from reports | Removes identifying and secret values from every report Driftwood uploads to Ocean Live and from the saved car-probe file: VINs keep their last 4 characters, MAC addresses their last byte, and e-mail addresses, serial numbers, SIM identifiers, tokens, keys, passwords and credentials become "(removed)" or end with their last 4 characters. | Net |
| BG-23 | Camera stop is retried | After the live cameras page gives up a camera, keeps asking the car data bridge to stop it (every second for 40 tries, then every 30 s) until the bridge confirms, remembers it across Driftwood restarts, and asks the bridge up to 3 more times to start the camera while the picture is missing. No setting and no toast. | Car, Bridge |
| BG-24 | Bridge keeps itself current | When the bridge is on the car, asks Ocean Live's feed for a newer bridge at most every 6 hours, while the car is in Park or the gear is unknown, and installs a newer version through Android's install screen under the title "Car data bridge". | Car, Net, Park, Bridge |
| BG-25 | Last battery reading kept | Keeps the OBD adapter's last battery percentage for up to 10 minutes after the last reading while driving, or 12 hours while parked, so route planning and answers still have a number ("Battery level from the car's last reading: <n> %") when the adapter is out of reach. Nothing is kept between runs of the app. | OBD |

## 14. Developer tools

Open from Settings → About → Developer options (SET-31). With it on, the Settings list gains two groups after About: **Dashcam (test)** (SET-33) and **Developer tools**, which is a single button, *Open developer tools*. That button opens a page of 21 collapsible groups, shown one after another as in the table below, plus *Stream test (Driftwood Box)* (FA-06). The rows below keep the code-level grouping; the group names on the page are listed in each row.

| ID | Feature | What it does | Needs |
|---|---|---|---|
| DEV-01 | ADB tools | Six page groups: **ADB on this car** (status of the car's ADB; the paragraph lists every permission it grants), **ADB to my computer** (the car connects to the computer and joins it to the car's ADB; on for 2 hours from the moment it was switched on, and only on the Wi-Fi it was switched on on; a warning to use it only on your own network), **Remote diagnostics** (BG-10), **App library** (the Library ID shortened until Show full ID is tapped, with a warning that it works like a password), **Install an app** (https download links, or a file from a USB stick) and **Commands** (run a command; switches for the Wi-Fi, Bluetooth and reverse bridges; the reverse bridge runs 30 minutes by hand and 2 hours when Reconnect automatically started it). All of it needs Developer options on and ends when it is switched off. | Dev, Car |
| DEV-02 | Car controls (test) | Offers test buttons for climate, windows, recirculation, ambient light and seat heat through Fisker's Alexa. | Dev, Car |
| DEV-03 | Checks | Six page groups: **Climate check** (uploads how the climate screen is built: its words, the windows, the log, and a picture of the climate screen), **Media sources check**, **Home screen**, **Newer Android check**, **App crashes**, **Memory** ("Free memory" closes the background processes of the apps you installed, never Fisker's or the apps picked in Start with the car; "Speed up all apps" compiles every installed app in the background, and a second tap shows how far it is). | Dev, Car |
| DEV-04 | Car checks | Five page groups: **Boot lock** (the boot state; reads *Unknown* on a unit that does not report it), **Back button**, **System screens** (the car's own hidden service screens), **Network check** (this unit's addresses, whether ADB answers and whether a computer is reachable; the result goes to Ocean Live only with "Send result to Ocean Live") and **Car probe** (a report on what the car interface lets an app read and on the installed apps, saved on the car and sent only on request). | Dev, Car |
| DEV-05 | Car data (VHAL) | Lets you browse every vehicle property Driftwood knows through the bridge (1,751 in eight categories; 641 are read-only and 12 gated) and try the 236 settable ones in Park. "Copy values" hides 78 identifying and credential properties (VIN, Wi-Fi password and name, MAC, key and phone serials, pairing QR) as "(hidden: private)"; the steering-column property can be set to 0 only, since the wheel is moved from the Steering wheel card (CAR-04). | Dev, Bridge |
| DEV-06 | Performance | Shows start time, frame times, memory and app size, with Compile now and a report. The restart that makes newly compiled code count waits while camping mode or dog mode is running. | Dev |
| DEV-07 | Dashcam (test) | Opens the dashcam test settings (see SET-33). | Dev, Cam |
| DEV-08 | Reconnect automatically (reverse bridge) | A switch under Developer tools → Commands that lets Driftwood reconnect the reverse ADB bridge by itself: it remembers the computer address that worked on each Wi-Fi and connects again when the car is on that Wi-Fi, for up to 2 hours each time, only while Developer options is on. Off by default; an update switched it off on cars that had it on. | Car, Dev, Net |
