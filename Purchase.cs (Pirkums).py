using System.ComponentModel.DataAnnotations:

namespace GymManagementAPI.Models
{
    public class Purchase
    {
        [Key]
        public int Id { get; set; }

        [Required]
        public DateTime PurchaseDate { get; set; } = DateTime.Now; // Pirkuma datums, pēc noklusējuma tagad

        // Ārējā atslēga uz Member tabulu
        [Required]
        public int MemberId { get; set; }
        public Member.Member { get; set; } // Navigācija

        // Ārējā atslēga uz Membership tabulu
        [Required]
        public int MembershipId { get; set; }
        public Membership.Membership { get; set; } // Navigācija
    }
}