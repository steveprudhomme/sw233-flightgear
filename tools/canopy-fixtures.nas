# FR : Réservé à une séance de contrôle avec --fdm=null, jamais à un vol JSBSim.
# EN: Only for a --fdm=null inspection session, never for a JSBSim flight.
# FR : Valeurs statiques pour afficher les surfaces et les deux occupants.
# EN: Static values to display control surfaces and both occupants.
foreach (var name; ['elevator-pos-rad', 'rudder-pos-rad', 'left-aileron-pos-rad', 'right-aileron-pos-rad']) {
    setprop('/fdm/jsbsim/fcs/' ~ name, 0);
}
setprop('/fdm/jsbsim/inertia/pointmass-weight-lbs', 170);
setprop('/fdm/jsbsim/inertia/pointmass-weight-lbs[1]', 150);
