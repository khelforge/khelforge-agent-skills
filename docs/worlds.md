# Build a world that survives a reverse shot

Start from the [asset workflow](modeling.md). Carry one measured scene through all camera directions. Model what supports action, casts a shadow, moves, appears in reflections or carries a story clue. Keep a private continuity map of changes over time.

## Construct a location

1. Sketch entrances, routes, camera positions, light sources, sightlines, obstacles and offscreen sound sources. Mark the action axis. Sketch the reverse too. If two adjoining shots imply incompatible rooms, resolve the floor plan before detailing walls.
2. Establish scale from reliable measurements. Block the floor, ceiling, doors, stairs, windows and supports. Walk the actual cast through in costume with their carried objects. Include the sweep of a door, space to turn and clearance for a camera.
3. Divide the build into a structural shell, repeatable modules, working props, dressing, breakable variants, collision shapes and lighting. Keep cutaway walls independent for filming. Compare light and reflections with the full wall before using a cutaway.
4. Put openings through the wall thickness. Add reveals, frames, seals, hinges and a latch with its real rotation axis. Test handle reach from both directions. A long lens through an open door reveals the far room and floor transition.
5. Establish where rain, air, power and people enter. Route conduits to equipment, drains to low points and furniture toward actual use. Choose a maintenance history. Put wear along paths, at handles and under moving parts.
6. Build the cheapest full action first. Add unique close surfaces only after the layout works. Keep variants for intact, disturbed, wet, damaged and repaired states as the script requires.

## Interiors and everyday objects

| Example | Model in this order | Animate and inspect |
| --- | --- | --- |
| Chair or sofa | Frame and floor contacts, seat foam, cover, seams and wrinkles | Load one side first. Test compression, shifting hips, partial recovery and a persistent crease. |
| Bed | Frame, mattress support, fitted sheet, blanket, pillow and contact proxies | Sit, roll and stand. The contact patch spreads under weight. Released corners can move while a trapped section stays held. |
| Drawer | Carcass, rails, stops, handle, contents and clearance | Pull from the handle. Check knuckles, stop travel, moving shadows and inertia of loose contents. |
| Cup and kettle | Closed body with inner wall, rim, foot, handle, spout and separate fluid | Test grip space, fill level, tilt, liquid continuity, residue and the ring left on the counter. |
| Window | Recess, frame, glass thickness, sash, latch, curtain and outside view | Match opening angle with reflections, admitted sound, cloth motion and the light falling on the floor. |
| Console | Casing, removable panels, controls, markings, glass, cables and indicator states | Test reach with occupied hands. A button should bottom out before the associated response unless designed otherwise. |

**Exercise.** Have a character enter, put a wet bag down, open a drawer and sit. Play from the entrance, a reverse and a floor-level camera. Follow the bag's weight, the damp mark, the drawer contents, the chair legs and the reflection in the window. Change the entry hand and identify exactly which objects must move.

## Market, street and city

- **Street section.** Build one cross-section with road crown, drainage, footpath, curb, entrances, stall setback, signage depth, wire clearance and service access. Place a person, delivery cart and turning vehicle before extending it. Use modular boundaries on real construction joints.
- **Stall kit.** Start with supports, canopy, ties and counter. Give boxes thickness and produce a support surface. Pack stock in layers with gravity, density and handling variation. A heap needs a recognizable base and a changing silhouette. Instance the still stock. Separate the few items that change hands.
- **Transaction.** Give every item an initial owner, position, count and final destination. Trace a purchase from shelf through weighing, wrapping, payment and pickup. Keep a clear surface for change and a reachable place for the bag. Check the next shot for magically replenished stock.
- **People.** Assign routes, goals, pauses and right of way. Reserve unobstructed lanes for the actors. Stagger step timing without changing planted foot travel. Keep individual paths and costume variants stable across cameras. A distant queue must advance for a reason.
- **City layers.** Use detailed geometry near moving cameras, linked modules at middle distance and simpler volumes at the skyline. Give façades actual depth near grazing angles. Place practical light sources within rooms. Preserve landmarks, road elevation, sun direction, haze and window states across the city.
- **Signs and titles.** Set type from approved wording. Give letters a physical substrate, mounting depth, paint or emission response and age appropriate to the location. Check the text from both sides, through glass and with subtitles on. If perspective brings signs together, prove the alignment along the full moving camera path.

## Ground vehicles

### Build one axle before the whole vehicle

1. Match the front, side and top views using wheelbase, track width, tire radius and ground plane. Mark wheel centres, passenger eye height, seating position, steering column and pedal reach. Check wheel wells at full lock and compression.
2. Build the outer panels with controlled curvature and separate door, hood and window seams. Sweep a long rectangular highlight across the body to find ripples. Add panel thickness, returns, trim, seals, hinges, mirrors and interior surfaces visible through glass.
3. Build one wheel as hub, rim, tire sidewall, contact patch and tread. Put the wheel origin on the axle. Separate the steering pivot, suspension travel and wheel spin. Confirm the local spin axis after mirroring.
4. Fit seats, controls, restraints and visible floor areas to the occupants. Show the hand finding the release, the door clearing the curb, the body lowering onto the seat and the belt crossing the correct shoulder. Test camera views through open and closed glass.
5. Rig a vehicle root, body suspension and separate wheel controls. Drive the spin from each wheel's measured rolling path. For a free roll without slip, angle in radians equals signed path length divided by effective rolling radius. In a turn, the outside wheels travel farther. Sliding and powered wheelspin need their own behavior.
6. Load the cargo, compress the tires, settle the suspension and inspect contact shadows. Test acceleration, coast, braking, reverse and a curb transition. Use the [rolling error exercise](film-production-tools.md#measure-rolling-error). Check the reflections and cabin sound at the same time.

### Vehicle variants

| Vehicle | Build the mechanism | Motion test |
| --- | --- | --- |
| Bicycle or motorbike | Head tube pivot, forks, two independent wheels, chain line, bars, controls, pegs and load | Turn, lean, stop and put a foot down. Match hands, steering, body balance and wheel paths. |
| Rail or suspended car | Track or cable path, carriage, wheel or hanger contact, cabin mount, doors and fixed stations | Follow the guide path through a bend. Separate drive movement from cabin swing. Check door alignment at the platform. |
| Boat | Hull section, waterline at load, deck levels, handrails, moorings, equipment and passenger support | Match roll and pitch to water, load and speed. Keep planted feet in deck space. Maintain wake direction after a cut. |
| Aircraft or drone | Airframe, articulated surfaces, gimbal, rotor discs, clearance envelopes and visible landing supports | Separate body attitude from camera stabilization. Check travel, banking, displaced dust, landing compression and shutter artifacts. |

These are cinematic representations. Derive visible behavior from cleared references and project scale. Keep any real-world engineering requirements outside the fictional model.

## Machines, robots and articulated tools

1. Draw the mechanism as a chain of rigid bodies. Mark the fixed base, driver, driven pieces, hinge axes, sliding limits, link lengths, cable attachments and contact points. Give each degree of freedom one owner.
2. Place an Empty on each pivot. Parent rigid panels to the appropriate link. Derive a sliding actuator's extension from the endpoints. Test that the rod stays inside its housing at full extension and avoids the back wall when retracted.
3. Route flexible lines through stable guides with enough free length at the farthest pose. Bend the middle and hold connectors fixed. Inspect tight bends near elbows, doors and rotating housings.
4. Test the motion with simple collision shapes. At both limits and during the fastest movement, check a side view, an overhead view and the delivery camera. Where a panel swings past a cable, inspect between frames.
5. Separate the command, mechanical response and return. A heavy assembly may have take-up, resistance, braking and residual motion. A locked joint must retain its state through the next shot. Coordinate the part that moves with the sound it makes.
6. Add replaceable covers, anti-slip surfaces, fasteners, lubrication marks, recessed controls and warning lights where they tell a story. Keep service access plausible. See the [working selector](modeling.md#build-a-working-deck-selector).

## Landscape, water and living systems

### Terrain and built structures

Block drainage direction, major rock planes, riverbed, banks, roads, foundations and the skyline before scattering rocks. Build cliff strata as large connected forms. Put smaller debris at breaks and low points. Check the camera close to the ground so stones rest on surfaces. For bridges or industrial buildings, establish load-bearing silhouettes, access routes, railing heights and a path for machinery before adding panel detail.

### Plant life and wildlife

- Start a tree with trunk taper, branching hierarchy and a crown silhouette. Use different branch lengths for light exposure. Place leaf clusters in local branch space. Anchor trunks and vary motion by branch stiffness. Compare two adjacent crowns to spot cloned movement.
- Scatter by slope, light, moisture, soil and human traffic. Keep paths clear. Break repeated silhouettes at the skyline. Cache or seed distributions so the same bush survives a reverse.
- For an animal, establish skeletal landmarks, support sequence and weight distribution from suitable references. Build the flexible spine and shoulder movement before fur or feathers. Test a start, turn, obstacle and stop. For wings, separate skeletal folding from feather overlap and check the silhouette during reversal.

### Surface states and simulations

| State | Geometry and material | Motion evidence |
| --- | --- | --- |
| River and wake | Establish bed depth, shoreline contact, current and water level before small ripples. | Flow around fixed rocks, wake persistence, reflection movement and foam travel. |
| Rain and puddles | Use shelter masks, runoff paths and low spots. Change roughness and color with accumulated wetness. | Verify splash scale, drip direction and sheltered dry areas across cuts. |
| Dust and smoke | Mark source, obstacle boundaries, airflow, temperature behavior and dissipation. | Check for leaks through thin surfaces, a reset at the cut or a cloud moving without cause. |
| Broken surface | Model intact and broken states with matching exterior UVs and new interior faces. | Activate pieces on impact, maintain the hole and track major fragments after settling. |

Use a low-cost simulation for direction first. Record the seed, time scale, domain, collision thickness, preroll, frame rate and cache revision. Compare larger shapes before increasing resolution. Follow the [water and effects workshop](film-production-tools.md#4-shoot-and-integrate-the-water) for integration.

## Deliver the location

Walk the primary route with the actual cast, run one working transaction or mechanical cycle and render both camera directions. Verify object state, hit points, weather, reflection, sound cues and available memory. Keep light and detailed assemblies aligned. Preserve intentional offscreen sound sources even if their geometry can be hidden for a camera.
