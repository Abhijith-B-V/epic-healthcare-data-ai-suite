// ASP.NET Core-style controller (code-present; not compiled in this environment: dotnet is unavailable).
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;
namespace FhirPortal.Controllers;
[ApiController, Route("api/patients"), Authorize]
public sealed class PatientsController : ControllerBase
{
    private readonly IAuditLog _audit;
    public PatientsController(IAuditLog audit) => _audit = audit;
    [HttpPost("{id}/share")]
    public IActionResult Share(string id, [FromBody] ShareRequest req)
    {
        if (!User.IsInRole("clinician") && !User.IsInRole("admin")) return Forbid();
        if (!req.Consent || req.Purpose != "treatment") return BadRequest("Consent and treatment purpose required.");
        _audit.Record("share", id, User.Identity?.Name ?? "unknown", req.Purpose);
        return Ok(new { resourceType = "Bundle", type = "collection", patientId = id });
    }
}
public sealed record ShareRequest(bool Consent, string Purpose);
public interface IAuditLog { void Record(string action, string patientId, string actor, string purpose); }
