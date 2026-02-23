using System.ComponentModel.DataAnnotations:

namespace GymManagementAPI.Models
{
    public class Member
    {
        [Key] // Šis lauks būs tabulas primārā atslēga (unikāls ID)
        public int Id { get; set; }

        [Required] // Šis lauks nevar būt tukšs datubāzē
        [MaxLength(100)]
        public string FullName { get; set; } = string.Empty;

        [Required]
        [EmailAddress] // Pārbauda, vai ir īsta e-pasta formātā
        public string Email { get; set; } = string.Empty;

        [Required]
        public string Phone { get; set; } = string.Empty;

        // Relācija: Vienam biedram var būt daudz abonementu (one-to-many)
        public ICollection<Membership> Memberships { get; set; } = new List<Membership>();
    }
}
public ICollection<Purchase> Purchases { get; set; } = new List<Purchase>()