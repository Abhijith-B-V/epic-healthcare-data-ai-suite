// C# rules-engine counterpart (code-present; not compiled here: dotnet unavailable).
using System.Collections.Generic;
namespace MedicationSafety;
public sealed record Alert(string Type, string Severity, string Message);
public sealed class MedicationSafetyEngine
{
    private static readonly (string,string)[] Interactions = { ("warfarin","aspirin"), ("warfarin","ibuprofen") };
    public IReadOnlyList<Alert> Check(IEnumerable<string> allergies, IEnumerable<string> currentMeds, string drug, int doseMg)
    {
        var alerts = new List<Alert>(); var current = new HashSet<string>(currentMeds);
        foreach (var (a,b) in Interactions)
            if ((drug==a && current.Contains(b)) || (drug==b && current.Contains(a)))
                alerts.Add(new Alert("interaction","high",$"{drug} interacts with existing medication"));
        return alerts;
    }
}
