var c = sw233_door;
var saved = [getprop("/gear/gear/wow"),getprop("/velocities/groundspeed-kt"),getprop("/sim/freeze/master"),getprop("/sim/freeze/clock")];
var count = 0;
var check = func(ok, name) { if (!ok) die("DOOR TEST: "~name); count += 1; };
setprop("/sim/freeze/master",0);setprop("/sim/freeze/clock",0);
setprop("/gear/gear/wow",1);setprop("/velocities/groundspeed-kt",0);
c.reset();check(getprop(c.base~"locked"),"reset locks");
check(c.request(1),"ground accepted");check(!getprop(c.base~"locked"),"unlock before moving");
c.step(0.05);check(c.position>0 and c.position<1,"progressive motion");
c.request(1);check(c.target==1,"repeated request stable");
var saved_target=c.target;c.stop();check(c.target==c.position,"manual stop holds");c.request(saved_target);
var p=c.position;setprop("/sim/freeze/master",1);c.step(0.05);check(c.position==p,"pause");setprop("/sim/freeze/master",0);
setprop("/velocities/groundspeed-kt",2);c.step(0.05);check(c.position==p and c.target==p,"stop moving holds");
check(!c.request(1),"rolling denied");c.request(0);for(var i=0;i<65;i+=1)c.step(0.05);check(c.position==0 and getprop(c.base~"locked"),"close locks");
setprop("/gear/gear/wow",0);setprop("/velocities/groundspeed-kt",0);check(!c.request(1),"airborne denied");
setprop("/gear/gear/wow",1);c.request(1);for(var i=0;i<65;i+=1)c.step(0.05);check(c.position==1,"fully open");
c.toggle();check(c.target==0,"handle toggles close");c.reset();check(c.position==0,"reset from open");
check(!c.stationary(nil,0) and !c.stationary(1,nil),"missing data denied");
# FR : Le modèle de vol nul peut ne pas créer le contact au sol. Restaurer son absence.
# EN: The null flight model can omit ground contact. Restore its absence.
var paths = ["/gear/gear/wow", "/velocities/groundspeed-kt", "/sim/freeze/master", "/sim/freeze/clock"];
for (var i=0; i<size(paths); i+=1) {
    if (saved[i] == nil) {
        var node = props.globals.getNode(paths[i]);
        if (node != nil) node.remove();
    } else setprop(paths[i], saved[i]);
}
setprop("/sim/sw233/door/tests-passed",count);
