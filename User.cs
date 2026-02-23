using Microsoft.AspNetCore.Identity;

namespace GymManagementAPI.Models
{
   
    public class User : IdentityUser
    {
       
        public string? FullName { get; set; }
    }
}
    public class User : IdentityUser
    {
        public string? FullName { get; set; }
        public string? RefreshToken { get; set; }
        public DateTime? RefreshTokenExpiryTime { get; set; }
    } 