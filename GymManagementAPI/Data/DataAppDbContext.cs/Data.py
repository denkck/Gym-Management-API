using Microsoft.AspNetCore.Identity.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore;
using GymManagementAPI.Models;

namespace GymManagementAPI.Data
{
    public class AppDbContext : IdentityDbContext<User>
    {
        public AppDbContext(DbContextOptions<AppDbContext> options) : base(options)
        {
        }

        public DbSet<Member> Members { get; set; }
        public DbSet<Membership> Memberships { get; set; }
        public DbSet<Trainer> Trainers { get; set; }
        public DbSet<WorkoutClass> WorkoutClasses { get; set; }
        public DbSet<Purchase> Purchases { get; set; }

        protected override void OnModelCreating(ModelBuilder modelBuilder)
        {
            base.OnModelCreating(modelBuilder);

            // Конфигурация связи между WorkoutClass и Trainer
            modelBuilder.Entity<WorkoutClass>()
                .HasOne(w => w.Trainer)
                .WithMany(t => t.WorkoutClasses)
                .HasForeignKey(w => w.TrainerId)
                .OnDelete(DeleteBehavior.Restrict);

            // Конфигурация связи между Purchase и Member
            modelBuilder.Entity<Purchase>()
                .HasOne(p => p.Member)
                .WithMany(m => m.Purchases)  // ИСПРАВЛЕНО: было Memberships, стало Purchases
                .HasForeignKey(p => p.MemberId)
                .OnDelete(DeleteBehavior.Restrict);

            // Конфигурация связи между Purchase и Membership
            modelBuilder.Entity<Purchase>()
                .HasOne(p => p.Membership)
                .WithMany(m => m.Purchases)
                .HasForeignKey(p => p.MembershipId)
                .OnDelete(DeleteBehavior.Restrict);
        }
    }
}