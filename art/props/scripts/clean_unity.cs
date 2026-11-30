// Remove superseded asset materials/textures only after new remaps are verified.
using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using UnityEditor;
using UnityEngine;
var removed=new List<string>();
foreach(var name in new[]{"Chaise","BancJuge","Marteau"}) {
    var dir="Assets/Dubito/Art/Props/"+name;
    var labels=name=="Marteau"?new[]{"Marteau_Head","Marteau_Handle"}:new[]{name};
    var keep=new HashSet<string>(labels.SelectMany(l=>new[]{dir+"/M_"+l+".mat",dir+"/T_"+l+"_BC.png",dir+"/T_"+l+"_N.png",dir+"/T_"+l+"_MetallicSmoothness.png"}));
    var dependencies=new HashSet<string>(AssetDatabase.GetDependencies(dir+"/"+name+".fbx",true));
    foreach(var file in Directory.GetFiles(dir).Select(p=>p.Replace('\\','/')).Where(p=>p.EndsWith(".png") || p.EndsWith(".mat"))) {
        if(keep.Contains(file))continue;
        if(dependencies.Contains(file))throw new Exception("Unexpected live dependency: "+file);
        if(!AssetDatabase.DeleteAsset(file))throw new Exception("Delete failed: "+file);
        removed.Add(file);
    }
}
AssetDatabase.SaveAssets();
return removed;
