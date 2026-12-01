package com.scouts.aot;

import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.EquipmentSlot;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.ClipContext;
import net.minecraft.world.level.Level;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.HitResult;
import net.minecraft.world.phys.Vec3;

/** Ultrahard Steel Blade: a sword that doubles as the 3D Maneuver Gear trigger. */
public class OdmBladeItem extends Item {
	private static final double RANGE = 48.0;

	public OdmBladeItem(Item.Properties properties) {
		super(properties);
	}

	@Override
	public InteractionResult use(Level level, Player player, InteractionHand hand) {
		ItemStack legs = player.getItemBySlot(EquipmentSlot.LEGS);
		if (!legs.is(ModItems.MANEUVER_GEAR)) {
			return InteractionResult.PASS; // no gear equipped -> behaves like a normal sword
		}

		Vec3 eye = player.getEyePosition();
		Vec3 end = eye.add(player.getLookAngle().scale(RANGE));
		BlockHitResult hit = level.clip(
			new ClipContext(eye, end, ClipContext.Block.COLLIDER, ClipContext.Fluid.NONE, player));
		if (hit.getType() == HitResult.Type.MISS) {
			return InteractionResult.FAIL; // nothing to anchor to
		}

		if (!level.isClientSide()) {
			        if (level.isClientSide()) {
            Vec3 from = player.position().add(0.0, player.getBbHeight() * 0.5, 0.0);
            Vec3 toAnchor = hit.getLocation().subtract(from);
            double dist = toAnchor.length();
            double power = Math.min(2.4, 0.7 + dist * 0.055);

            Vec3 motion = player.getDeltaMovement().scale(0.35)
                .add(toAnchor.normalize().scale(power))
                .add(0.0, 0.18, 0.0);
            player.setDeltaMovement(motion);
        }
        player.resetFallDistance();

        if (!level.isClientSide()) {
            legs.hurtAndBreak(1, player, EquipmentSlot.LEGS);
            level.playSound(null, player.getX(), player.getY(), player.getZ(),
                SoundEvents.FIREWORK_ROCKET_LAUNCH, SoundSource.PLAYERS, 0.7F, 1.4F);
            player.getCooldowns().addCooldown(player.getItemInHand(hand), 15);
        }
